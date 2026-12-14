"""Load run records + transcripts + reader outputs for a phase."""
import json, os
def load(phase):
    if phase in ("human", "pilot_human", "human_x"):  # real-human steer runs (Checkpoint B/C)
        want = {"human": "human", "pilot_human": "pilot", "human_x": "human_x"}[phase]
        recs = [json.loads(l) for l in open("runs/human_runs.jsonl", encoding="utf-8")] if os.path.exists("runs/human_runs.jsonl") else []
        dp = "runs/human_discarded.jsonl"  # operator protocol slips, logged before any S5 analysis (D40)
        bad = {json.loads(l)["run_id"] for l in open(dp, encoding="utf-8")} if os.path.exists(dp) else set()
        recs = [r for r in recs if r["run_id"] not in bad and r.get("phase") == want and os.path.exists(f"runs/transcripts/{r['run_id']}.json")]
        if phase == "human":
            from analysis.s5_blocks import complete_only
            recs = complete_only(recs)  # D41
    else:
        recs = json.load(open(f"runs/{phase}_results.json"))
    out = []
    for r in recs:
        if not r or "run_id" not in r or r.get("skipped"): continue
        t = json.load(open(f"runs/transcripts/{r['run_id']}.json", encoding="utf-8"))
        rp = f"runs/readers/{r['run_id']}.json"
        R = json.load(open(rp, encoding="utf-8")) if os.path.exists(rp) else {}
        out.append({**r, "run": t, "R": R})
    return out, recs
