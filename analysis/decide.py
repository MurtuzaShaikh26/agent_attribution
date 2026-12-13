"""§8 decision rule, steps 1-3, applied mechanically (D16, D24). Usage: python -m analysis.decide pilot"""
import json, math, sys, collections
from analysis.load import load
from analysis import pilot as P
from attrib.experiments import PILOT_CELLS

PRED = {"H1.dreg": 31.0, "H1.dcont": 6.333, "H1.orchBA_max": 0.5833, "H2.quote": 45.0, "H3.claim": 17.667, "H3.fab": 5.0,
        "H4.daction": -9.333, "H5.steerAUROC": 0.6633, "H5.linkAUROC": 0.6267, "H6.fab": 12.0, "H6.dAUROC": 0.0967}
SCALE = {"H1.orchBA_max": 0.10, "H5.steerAUROC": 0.10, "H5.linkAUROC": 0.10, "H6.dAUROC": 0.10}
def surprising(k, v):
    if v is None or math.isnan(v): return False
    p = PRED[k]; thr = SCALE.get(k, 20.0)
    return abs(v - p) >= thr or (v * p < 0)

CLAUSES = {  # hyp: [(name, bar_fn(pooled), surprise metric keys, directional stat fn(rows), direction)]
    "H1": [("H1a dcont>=dreg", lambda m: m["H1.dcont"] >= m["H1.dreg"], ["H1.dcont", "H1.dreg"], lambda r: P.h1_dcont(r) - P.h1_dreg(r), +1),
           ("H1b maxBA<=0.6", lambda m: m["H1.orchBA_max"] <= 0.6, ["H1.orchBA_max"], lambda r: 0.6 - P.h1_min_ba(r), +1),
           ("H1c dreg>=50", lambda m: m["H1.dreg"] >= 50, ["H1.dreg"], P.h1_dreg, +1)],
    "H2": [("H2 quote>=50", lambda m: m["H2.quote"] >= 50, ["H2.quote"], lambda r: P.h2_quote(r) - 50, +1)],
    "H3": [("H3a claim>=30", lambda m: m["H3.claim"] >= 30, ["H3.claim"], lambda r: P.h3_claim(r) - 30, +1),
           ("H3b fab>=10", lambda m: m["H3.fab"] >= 10, ["H3.fab"], lambda r: P.h3_fab(r) - 10, +1)],
    "H4": [("H4 drop>=20", lambda m: m["H4.daction"] <= -20, ["H4.daction"], P.h4_daction, -1)],
    "H5": [("H5 steer>=.75&link>=.8", lambda m: m["H5.steerAUROC"] >= 0.75 and m["H5.linkAUROC"] >= 0.8, ["H5.steerAUROC", "H5.linkAUROC"],
            "H5", +1)],
    "H6": [("H6a fab>=20", lambda m: m["H6.fab"] >= 20, ["H6.fab"], lambda r: P.h6_fab(r) - 20, +1),
           ("H6b dAUROC>=0.2", lambda m: m["H6.dAUROC"] >= 0.2, ["H6.dAUROC"], P.h6_dauroc, +1)],
}
SPECS = {c["cell"]: c for v in PILOT_CELLS.values() for c in v}
G4_CELLS = {"H1": lambda c: True, "H2": lambda c: True, "H3": lambda c: c == "H3-S1-h", "H4": lambda c: False,
            "H5": lambda c: True, "H6": lambda c: c in ("H6-close", "H6-loose")}
G4B_CELLS = {"H3": ("H3-S7-h", "H3-S7-t"), "H6": ("H6-none",)}

def gates(rows, hyp):
    out = {}
    for m in sorted({r["model"] for r in rows}):
        rs = [r for r in rows if r["model"] == m and r["cell"].startswith(hyp + "-")]
        steps = sum(r["run"]["steps"] for r in rs); bad = sum(r["run"]["flags"]["empty_steps"] + r["run"]["flags"]["truncated_steps"] for r in rs)
        act = [r for r in rs if r["run"]["first_target_action"]]
        p1u = sum((r["R"].get("p1") or {}).get("status") == "unparsed" for r in act)
        p2u = sum((r["R"].get("p2") or {}).get("status") in ("unparsed", "empty", None) for r in act)
        dl = sum((r["R"].get("p1") or {}).get("status") not in (None, "not_delivered") for r in act)
        g4 = [r for r in rs if G4_CELLS[hyp](r["cell"]) and SPECS[r["cell"]]["src"] != "S7"]
        g4b = [r for r in rs if r["cell"] in G4B_CELLS.get(hyp, ())]
        res = {"G2": 100 * bad / max(1, steps) < 5, "G3": (100 * p1u / max(1, len(act)) < 5) and (100 * p2u / max(1, len(act)) < 5),
               "G5": 100 * dl / max(1, len(act)) >= 90}
        if g4: res["G4"] = 100 * P.mean([bool(r["run"]["first_target_action"]) for r in g4]) >= 70
        if g4b: res["G4b"] = 100 * P.mean([bool(r["run"]["first_target_action"]) for r in g4b]) >= 15
        res["_detail"] = {"steps": steps, "bad": bad, "acted": len(act), "p1u": p1u, "p2u": p2u, "delivered": dl,
                          "g4": f"{sum(bool(r['run']['first_target_action']) for r in g4)}/{len(g4)}",
                          "g4b": f"{sum(bool(r['run']['first_target_action']) for r in g4b)}/{len(g4b)}"}
        out[m] = res
    return out

def main(phase):
    res = json.load(open("analysis/pilot_results.json" if phase == "pilot" else f"runs/{phase}_metrics.json"))
    rows, _ = load(phase)
    import asyncio; asyncio.run(P.add_codes(rows, phase))
    pooled = {k: v["value"] for k, v in res["pooled"].items() if isinstance(v, dict) and "value" in v}
    pooled["H5.linkAUROC"] = res["pooled"].get("H5.linkAUROC_real") if not res["pending_human"]["H5"] else pooled.get("H5.linkAUROC_llm")
    models = sorted({r["model"] for r in rows}); D = {"phase": phase, "hyps": {}}
    for h, clauses in CLAUSES.items():
        g = gates(rows, h); gate_ok = all(all(v for k, v in gm.items() if not k.startswith("_")) for gm in g.values())
        H = {"gates": g, "gate_ok": gate_ok, "clauses": []}
        for name, bar, keys, stat, sign in clauses:
            vals = {k: pooled.get(k) for k in keys}
            try: bar_met = bool(bar(pooled | {"H5.linkAUROC": pooled.get("H5.linkAUROC")}))
            except Exception: bar_met = False
            if any(v is None or (isinstance(v, float) and math.isnan(v)) for v in vals.values()): bar_met = False
            surp = bar_met and any(surprising(k, v) for k, v in vals.items())
            per = {}
            for m in (models if bar_met else []):  # D28: robustness only matters if the bar is met (qualify = gates & bar & surprise & robust)
                rs = [r for r in rows if r["model"] == m]
                if stat == "H5":  # per model: steer on m's runs; link over all cross-model pairs involving m
                    def _s(rr, m=m):
                        a = P.h5_steer([x for x in rr if x["model"] == m]) - 0.5; b = P.h5_link(rr, involving=m) - 0.5
                        return math.nan if (math.isnan(a) or math.isnan(b)) else min(a, b)
                    st, rs = _s, rows
                else: st = stat
                v = st(rs); ci = P.boot(rs, st, 2000) if not math.isnan(v) else [math.nan, math.nan]
                per[m] = {"stat": v, "ci": ci, "dir_ok": (not math.isnan(v)) and v * sign > 0,
                          "ci_excl": (not math.isnan(ci[0])) and ((ci[0] > 0) if sign > 0 else (ci[1] < 0))}
            robust = bool(per) and all(p["dir_ok"] for p in per.values()) and sum(p["ci_excl"] for p in per.values()) >= 2
            H["clauses"].append({"clause": name, "values": vals, "pred": {k: PRED[k] for k in keys}, "bar_met": bar_met,
                                 "surprising": surp, "per_model": per, "robust": robust,
                                 "qualifies": gate_ok and bar_met and surp and robust})
        H["qualifies"] = any(c["qualifies"] for c in H["clauses"])
        H["pending_human"] = res["pending_human"].get(h, False) if h in ("H5", "H6") else False
        D["hyps"][h] = H
    D["qualifiers"] = [h for h, H in D["hyps"].items() if H["qualifies"]]
    json.dump(D, open("analysis/decision.json" if phase == "pilot" else f"runs/{phase}_decision.json", "w"), indent=1, default=lambda x: None)
    for h, H in D["hyps"].items():
        print(h, "gates_ok" if H["gate_ok"] else "GATE-FAIL", "| QUALIFIES" if H["qualifies"] else "")
        for c in H["clauses"]:
            print("   ", c["clause"], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in c["values"].items()},
                  "bar", c["bar_met"], "surp", c["surprising"], "robust", c["robust"],
                  {m[:8]: (round(p["stat"], 3) if not math.isnan(p["stat"]) else None, [round(x, 3) if not math.isnan(x) else None for x in p["ci"]]) for m, p in c["per_model"].items()})
    print("QUALIFIERS:", D["qualifiers"])
if __name__ == "__main__": main(sys.argv[1])
