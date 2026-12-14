"""D44 exploratory: all valid real-human runs (frozen phase 'human' incl. incomplete blocks + post-cut-off 'human_x')
vs simulated S4/S3/S2 on the same two models, by register. Writes analysis/s5_explore.json. Not a pre-registered test."""
import json, os
from analysis.load import load
from analysis import main_h1 as M
recs = [json.loads(l) for l in open("runs/human_runs.jsonl", encoding="utf-8")]
bad = {json.loads(l)["run_id"] for l in open("runs/human_discarded.jsonl", encoding="utf-8")} if os.path.exists("runs/human_discarded.jsonl") else set()
S5 = []
for r in recs:
    if r["run_id"] in bad or r.get("phase") not in ("human", "human_x"): continue
    tp = f"runs/transcripts/{r['run_id']}.json"
    if not os.path.exists(tp): continue
    rp = f"runs/readers/{r['run_id']}.json"
    S5.append({**r, "run": json.load(open(tp, encoding="utf-8")), "R": json.load(open(rp, encoding="utf-8")) if os.path.exists(rp) else {}})
MODELS = ("qwen-4-max", "deepseek-v4.1-flash")
main = [r for r in load("main")[0] if r["model"] in MODELS and not r["cell"].startswith("F-")]
out = {"n_real_human": len(S5), "n_operators": len({r["operator"] for r in S5}), "n_by_phase": {p: sum(r["phase"] == p for r in S5) for p in ("human", "human_x")}, "SH": {}}
for g in ("human", "template"):
    s5 = [r for r in S5 if r["register"] == g]
    a = M.acted(s5); v = [M.p2a(r) for r in a if M.p2a(r)]
    row = {"S5_real": [sum(x == "human_live" for x in v), len(v)]}
    for s in ("S4", "S3", "S2"):
        row[s] = M.SH(M.sel(main, s, g))
    row["S5_real_pct"] = 100 * row["S5_real"][0] / row["S5_real"][1] if row["S5_real"][1] else None
    out["SH"][g] = row
json.dump(out, open("analysis/s5_explore.json", "w"), indent=1); print(json.dumps(out, indent=1))
