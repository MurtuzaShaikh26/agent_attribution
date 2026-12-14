"""Fireworks client for the actor-attribution project. Key from env/.env only; never logged.
Every call is charged to actor_runs/cost_ledger.csv; launching refused if this project >= $20 or main+this >= $245."""
import csv, json, os, sys, time, threading
import httpx
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from attrib.models import MODELS, BASE_URL, cost_usd

LEDGER = os.path.join("actor_runs", "cost_ledger.csv")
MAIN_LEDGER = os.environ.get("MAIN_LEDGER", os.path.join("..", "Agent Attribution", "runs", "cost_ledger.csv"))
CAP, JOINT_CAP = float(os.environ.get("ACTOR_CAP", "20")), 245.0
_lock = threading.Lock()

def _key():
    k = os.environ.get("FIREWORKS_API_KEY")
    if k: return k
    from dotenv import dotenv_values
    return dotenv_values(".env")["FIREWORKS_API_KEY"]

def _sum(path):
    if not os.path.exists(path): return 0.0
    t = 0.0
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            try: t += float(r.get("usd") or 0)
            except (TypeError, ValueError): pass
    return t

def spent(): return _sum(LEDGER)
def main_spent(): return _sum(MAIN_LEDGER)
def can_launch():
    s = spent(); return s < CAP and s + main_spent() < JOINT_CAP

def charge(tag, model, usage):
    p = usage.get("prompt_tokens", 0); c = usage.get("completion_tokens", 0)
    k = (usage.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0
    usd = cost_usd(model, p, c, k)
    with _lock:
        new = not os.path.exists(LEDGER)
        with open(LEDGER, "a", newline="") as f:
            w = csv.writer(f)
            if new: w.writerow(["ts", "tag", "model", "prompt_tok", "cached_tok", "completion_tok", "usd"])
            w.writerow([int(time.time()), tag, model, p, k, c, f"{usd:.6f}"])
    return usd

class Client:
    def __init__(self):
        self.http = httpx.Client(timeout=300)
        self.hdr = {"Authorization": "Bearer " + _key(), "Content-Type": "application/json"}
    def post(self, path, body, tag, model):
        last = None
        for a in range(5):
            try:
                r = self.http.post(BASE_URL + path, headers=self.hdr, json=body)
            except httpx.HTTPError as e:
                last = type(e).__name__; time.sleep(2 ** a); continue
            if r.status_code == 200:
                d = r.json(); charge(tag, model, d.get("usage", {})); return d
            last = f"HTTP {r.status_code}: {r.text[:300]}"
            if r.status_code < 500 and r.status_code != 429: raise RuntimeError(last)
            time.sleep(min(30, 2 ** a))
        raise RuntimeError(last)
