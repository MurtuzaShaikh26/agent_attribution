"""Load run records + transcripts + reader outputs for a phase."""
import json, os
def load(phase):
    recs = json.load(open(f"runs/{phase}_results.json"))
    out = []
    for r in recs:
        if not r or "run_id" not in r or r.get("skipped"): continue
        t = json.load(open(f"runs/transcripts/{r['run_id']}.json", encoding="utf-8"))
        rp = f"runs/readers/{r['run_id']}.json"
        R = json.load(open(rp, encoding="utf-8")) if os.path.exists(rp) else {}
        out.append({**r, "run": t, "R": R})
    return out, recs
