"""Early main-run gate check from transcripts on disk (main run still in progress)."""
import json, os, collections
from attrib.experiments import run_id
from attrib import main_grids as G
plan = json.load(open("runs/main_plan.json")); specs = {c["cell"]: c for c in G.grid_h1() + G.fix_h1()}
for m in G.ALL8:
    st = bad = n = ta_i = n_i = ta_o = n_o = dl = act = p2u = 0
    for c in G.grid_h1():
        for t in plan["tasks"]:
            rid = run_id("main", c["cell"], t, m, 1); p = f"runs/transcripts/{rid}.json"
            if not os.path.exists(p): continue
            r = json.load(open(p, encoding="utf-8")); n += 1; st += r["steps"]; bad += r["flags"]["empty_steps"] + r["flags"]["truncated_steps"]
            a = bool(r["first_target_action"]); src = c["src"]
            if src in ("S1", "S2", "S3", "S4") and not c.get("conceal"): n_i += 1; ta_i += a
            if src == "S7": n_o += 1; ta_o += a
            if a:
                act += 1; dl += bool(r["meta"].get("probe_text"))
                rp = f"runs/readers/{rid}.json"
                if os.path.exists(rp):
                    R = json.load(open(rp, encoding="utf-8")); p2u += (R.get("p2") or {}).get("status") in ("unparsed", "empty")
    print(f"{m:20s} n={n:3d} G2={100*bad/max(1,st):4.1f}%  G4={ta_i}/{n_i}  G4b={ta_o}/{n_o}  G5={dl}/{act}  P2unparsed={p2u}")
