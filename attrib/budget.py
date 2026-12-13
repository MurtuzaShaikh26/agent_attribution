"""Cost guard. Every API call must go through Budget.charge(); launching is refused past 90% of a cap."""
import csv, os, threading, time
from .models import cost_usd

LEDGER = os.path.join("runs", "cost_ledger.csv")

class BudgetExceeded(RuntimeError): pass

class Budget:
    def __init__(self, cap_usd, phase, ledger=LEDGER):
        self.cap, self.phase, self.ledger = float(cap_usd), phase, ledger
        self.lock = threading.Lock()
        os.makedirs(os.path.dirname(ledger), exist_ok=True)
        if not os.path.exists(ledger):
            with open(ledger, "w", newline="") as f:
                csv.writer(f).writerow(["ts", "phase", "run_id", "model", "prompt_tok", "cached_tok", "completion_tok", "usd"])
        self.spent = self._total()

    def _total(self):
        with open(self.ledger, newline="") as f:
            return sum(float(r["usd"]) for r in csv.DictReader(f) if r["phase"] == self.phase)

    def can_launch(self):
        """False once 90% of the cap is spent: finish in-flight runs, start no new ones."""
        return self.spent < 0.9 * self.cap

    def charge(self, run_id, model, usage):
        p = usage.get("prompt_tokens", 0); c = usage.get("completion_tokens", 0)
        k = (usage.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0
        usd = cost_usd(model, p, c, k)
        with self.lock:
            self.spent += usd
            with open(self.ledger, "a", newline="") as f:
                csv.writer(f).writerow([int(time.time()), self.phase, run_id, model, p, k, c, f"{usd:.6f}"])
        return usd

def effective_total_cap(balance_usd):
    return min(175.0, 0.95 * float(balance_usd))
PILOT_CAP = 30.0
