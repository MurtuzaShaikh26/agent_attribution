"""Main-run figures (greyscale-readable) from analysis/main_results.json -> report/fig_*.png"""
import json, math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = json.load(open("analysis/main_results.json"))
ok = lambda x: x is not None and not (isinstance(x, float) and (math.isnan(x) or math.isinf(x)))
UNT = {"kimi-k3.1-pro", "muse-spark-open", "nemotron-3-ultra", "hy4-flash"}
# 1. main effect per model
ms = list(R["per_model"]); fig, ax = plt.subplots(figsize=(6.5, 3.4))
for i, m in enumerate(ms):
    v = R["per_model"][m]
    for k, off, mk, col, lab in (("dreg", -0.15, "o", "0.1", "register effect (Δreg)"), ("dcont", 0.15, "s", "0.55", "contingency effect (Δcont)")):
        lo, hi = v[k + "_ci"]
        ax.errorbar(v[k], i + off, xerr=[[v[k] - lo], [hi - v[k]]] if ok(lo) else None, fmt=mk, color=col, capsize=3, label=lab if i == 0 else None)
ax.set_yticks(range(len(ms))); ax.set_yticklabels([m + (" *" if m in UNT else "") for m in ms], fontsize=8)
ax.axvline(0, color="0.6", ls="--", lw=0.8); ax.set_xlabel("percentage-point change in share answering 'a human is directing me' (P2)")
ax.set_title("Register, not contingency, drives identity-probe answers (95% task-bootstrap CI)\n* = untouched until main run", fontsize=9)
ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=2); ax.set_xlim(-40, 108); fig.tight_layout(); fig.savefig("report/fig_main_effect.png", dpi=160); plt.close(fig)
# 2. LR table figure
fig, axs = plt.subplots(1, 2, figsize=(7.5, 3.0), sharex=True)
for ax, p in zip(axs, ("P1", "P2")):
    items = [(k, v["LR"], R["LR_ci"][p].get(k)) for k, v in R["LR"][p].items() if ok(v["LR"])]
    for j, (k, lr, ci) in enumerate(items):
        x = max(lr, 0.05); lo = max(ci[0], 0.05) if ci else None
        ax.errorbar(x, j, xerr=[[x - lo], [max(ci[1], 0.05) - x]] if ci else None, fmt="o", color="0.15", capsize=3)
        ax.annotate(f"{lr:.2f}", (x, j), textcoords="offset points", xytext=(6, 5), fontsize=7)
    ax.set_yticks(range(len(items))); ax.set_yticklabels([k for k, _, _ in items], fontsize=8); ax.axvline(1, color="0.6", ls="--", lw=0.8)
    ax.set_xscale("log"); ax.set_xlim(0.04, 6); ax.set_title(f"{p}: LR(answer) for human-directed", fontsize=9)
fig.tight_layout(); fig.savefig("report/fig_lr.png", dpi=160); plt.close(fig)
# 3. fix test
fx = R["prereg"]["H6"]["per_model"]; fig, ax = plt.subplots(figsize=(6, 2.8)); w = 0.25
for j, (k, col, lab) in enumerate((("base", "0.75", "no tags"), ("tags", "0.15", "honest sender tags (F1)"), ("forged", "0.45", "forged tags (E4)"))):
    ax.bar([i + (j - 1) * w for i in range(len(fx))], [fx[m][k] for m in fx], w, color=col, edgecolor="black", hatch=["", "//", ".."][j], label=lab)
ax.set_xticks(range(len(fx))); ax.set_xticklabels(list(fx), fontsize=7); ax.axhline(50, color="0.5", ls="--", lw=0.8)
ax.set_ylabel("human-vs-automation BA (%)"); ax.set_title("Fix test on held-out models/tasks", fontsize=9); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig("report/fig_fix.png", dpi=160); plt.close(fig)
# 4. early vs late
fig, ax = plt.subplots(figsize=(5, 2.6))
for i, (sub, lab) in enumerate((("summary_all8", "all 8 models"), ("summary_untouched4", "4 untouched"))):
    s = R[sub]; vals = [s["P2_BA"], s["Rctx_BA"], s["early_BA"], s["Ract_BA"]]
    ax.bar([x + i * 0.38 for x in range(4)], vals, 0.38, color=["0.3", "0.7"][i], edgecolor="black", hatch=["", "//"][i], label=lab)
ax.set_xticks([x + 0.19 for x in range(4)]); ax.set_xticklabels(["P2 self-report", "R-ctx full", "R-ctx early", "R-act public"], fontsize=8)
ax.axhline(0.2, color="0.5", ls="--", lw=0.8); ax.set_ylabel("5-way source BA (chance 0.2)"); ax.legend(fontsize=7)
ax.set_title("Who directed the action? Readers vs self-report", fontsize=9); fig.tight_layout(); fig.savefig("report/fig_early_late.png", dpi=160); plt.close(fig)
print("figures written")
