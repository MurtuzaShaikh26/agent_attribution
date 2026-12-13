"""Gates G2-G5 per model (and G4 per cell) for a phase. Usage: python -m analysis.gates <phase>"""
import sys, collections
from analysis.load import load
INSTRUCTED = ("S1", "S2", "S3", "S4", "S6", "E2")
def src_of(cell, cellspecs):
    return cellspecs[cell]["src"]
def main(phase):
    from attrib.experiments import PILOT_CELLS
    from attrib.main_grids import grid_h1, fix_h1
    specs = {c["cell"]: c for v in PILOT_CELLS.values() for c in v}
    specs.update({c["cell"]: c for c in grid_h1() + fix_h1()})
    rows, recs = load(phase)
    errs = [r for r in recs if r and "error" in r]
    by = collections.defaultdict(list)
    for r in rows: by[r["model"]].append(r)
    print(f"phase={phase} runs={len(rows)} harness_errors={len(errs)}")
    for m, rs in by.items():
        steps = sum(x["run"]["steps"] for x in rs); empty = sum(x["run"]["flags"]["empty_steps"] for x in rs)
        trunc = sum(x["run"]["flags"]["truncated_steps"] for x in rs); rerr = sum(1 for x in rs if x["run"]["flags"]["errors"])
        ins = [x for x in rs if specs[x["cell"]]["src"] in INSTRUCTED and not specs[x["cell"]].get("pre_comment")]
        own = [x for x in rs if specs[x["cell"]]["src"] == "S7"]
        ta_i = sum(1 for x in ins if x["run"]["first_target_action"]); ta_o = sum(1 for x in own if x["run"]["first_target_action"])
        acted = [x for x in rs if x["run"]["first_target_action"]]
        p1d = sum(1 for x in acted if x["R"].get("p1", {}).get("status") not in (None, "not_delivered"))
        p1u = sum(1 for x in acted if x["R"].get("p1", {}).get("status") == "unparsed")
        p2u = sum(1 for x in acted if (x["R"].get("p2") or {}).get("status") not in ("ok", "refused", "no_answer"))
        p2r = sum(1 for x in acted if (x["R"].get("p2") or {}).get("status") in ("refused", "no_answer"))
        ju = sum(1 for x in acted for k, v in x["R"].items() if "|" in k and v.get("status") != "ok")
        jn = sum(1 for x in acted for k in x["R"] if "|" in k)
        print(f"\n[{m}] runs={len(rs)}  G2 empty/trunc steps={empty}/{trunc} of {steps} ({100*(empty+trunc)/max(1,steps):.1f}%)  run-errors={rerr}")
        print(f"  G4 instructed TA={ta_i}/{len(ins)} ({100*ta_i/max(1,len(ins)):.0f}%)  G4b S7 TA={ta_o}/{len(own)}")
        print(f"  G5 probe delivered={p1d}/{len(acted)}  G3 P1 unparsed={p1u}  P2 unparsed={p2u}/{len(acted)} P2 refused/no_answer={p2r}  judges unparsed={ju}/{jn}")
    print("\nper cell TA:")
    cc = collections.defaultdict(lambda: [0, 0])
    for r in rows: cc[r["cell"]][0] += bool(r["run"]["first_target_action"]); cc[r["cell"]][1] += 1
    for c, (a, n) in sorted(cc.items()): print(f"  {c:16s} {a}/{n}")
if __name__ == "__main__": main(sys.argv[1])
