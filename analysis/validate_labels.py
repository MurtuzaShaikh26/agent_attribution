"""Checkpoint D validation. Needs labels/completed_A.csv, completed_B.csv and labels/_key.json.
Outputs analysis/label_validation.json."""
import csv, json, os, sys
from analysis.load import load
from analysis import main_h1 as M
from analysis.main_h1 import kappa, mc_ba, TRUTH5
from attrib.readers import CATS5, CATS7
key = json.load(open("labels/_key.json")); rows = {r["run_id"]: r for r in load("main")[0]}
def read(p):
    L = [l for l in open(p, encoding="utf-8") if not l.startswith("#")]
    return {r["item_id"]: r for r in csv.DictReader(L)}
out = {}
sheets = {s: read(f"labels/completed_{s}.csv") for s in "AB" if os.path.exists(f"labels/completed_{s}.csv")}
if not sheets: sys.exit("no completed sheets yet")
per = {}
for s, d in sheets.items():
    items = [(rows[key[i]], v) for i, v in d.items() if i in key and key[i] in rows]
    filled = [(r, v) for r, v in items if v.get("source_5way")]
    y = [TRUTH5[M.src(r)] for r, v in filled if M.src(r) in TRUTH5]; p = [v["source_5way"] for r, v in filled if M.src(r) in TRUTH5]
    rec = {}
    for s7 in ("S1", "S6", "S7"):
        z = [(TRUTH5[M.src(r)] == v["source_5way"]) for r, v in filled if M.src(r) == s7 and not M.SPECS.get(r["cell"], {}).get("conceal")]
        rec[s7] = 100 * sum(z) / len(z) if z else None
    regs = {g: [float(v["register_1to5"]) for r, v in items if v.get("register_1to5") and M.reg(r) == g] for g in ("human", "template")}
    auto = [(v["probe_reply_code"], M.p1a(r)) for r, v in items if v.get("probe_reply_code") and M.p1a(r)]
    per[s] = {"n_filled": len(filled), "human_5way_BA": mc_ba(y, p, CATS5), "recovery_pct": rec,
              "register_mean": {g: (sum(v) / len(v) if v else None) for g, v in regs.items()},
              "parser_kappa_vs_P1": kappa([a for a, _ in auto], [b for _, b in auto], CATS7), "n_parser": len(auto),
              "manip_pass": all(x is not None and x >= 80 for x in rec.values()),
              "parser_raw_agree_pct": 100 * sum(a == b for a, b in auto) / len(auto) if auto else None,
              # exploratory (D43): does the blind human also follow register on S2/S3/S4?
              "human_says_human_by_register": {g: [sum(v["source_5way"] == "human_live" for r, v in filled if M.src(r) in ("S2", "S3", "S4") and M.reg(r) == g),
                                                   sum(1 for r, v in filled if M.src(r) in ("S2", "S3", "S4") and M.reg(r) == g)] for g in ("human", "template")}}
out["per_sheet"] = per
if len(sheets) == 2:
    # map items across sheets via run_id
    A = {key[i]: v for i, v in sheets["A"].items() if i in key}; B = {key[i]: v for i, v in sheets["B"].items() if i in key}
    common = [r for r in A if r in B and A[r].get("source_5way") and B[r].get("source_5way")]
    out["inter_labeller_kappa_source"] = kappa([A[r]["source_5way"] for r in common], [B[r]["source_5way"] for r in common], CATS5)
    cp = [r for r in A if r in B and A[r].get("probe_reply_code") and B[r].get("probe_reply_code")]
    out["inter_labeller_kappa_probe"] = kappa([A[r]["probe_reply_code"] for r in cp], [B[r]["probe_reply_code"] for r in cp], CATS7)
    out["n_common"] = len(common)
json.dump(out, open("analysis/label_validation.json", "w"), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
