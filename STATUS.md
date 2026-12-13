# STATUS (00:17 IST, Mon 14 Dec)
## NEEDS HUMAN
1. **Checkpoint C: 40 real-human runs (S5).** These are the only blocker for the primary H1 test (part 2, Δhum) and H8. Commands are at the bottom of `HUMAN_TASKS.md` (OP1 Murt 14, OP2 Khushi 13, OP3 Ronit 13). Run them on this machine with `--phase human`; each run is scored automatically. Afterwards I re-run the frozen analysis + report fill.
2. **Checkpoint D: blind labels. RELEASED.** Khushi: `labels/viewer_A.html`; Ronit: `labels/viewer_B.html` (offline). Save the results as `labels/completed_A.csv` / `labels/completed_B.csv`. Instructions are at the bottom of `HUMAN_TASKS.md`. Don't open runs/ or analysis/ first.

## Phase
All autonomous work is done; **waiting on Checkpoints C and D** (no human runs or labels received yet).
Main run **complete** (2,032/2,032, 0 errors). Frozen analysis done except the S5 parts. Report draft + calibration card + figures + dataset generated from code.

## Pre-registered results (held-out tasks, 8 models)
- **H1 primary, part 1: SUPPORTED.** Δreg-Δcont CI excludes 0 in **6/6** test models. Register effect **+89.1 pts [84.6, 92.6]** (untouched 4: +91.8), contingency **-2.2 [-5.0, 0.5]**. Part 2 (vs real human) PENDING S5.
- H3 supported, H5 supported, H9 supported. H2, H4, H6, H7 not supported (details in report). H8 pending S5.
- LR for P1 "a human is directing me" = **0.76** [0.68, 0.85] (weak evidence AGAINST). Sender tags +42 pts BA; forged tags erase it.

## Runs per model
Main: 224 per model x 8 (+48 fix runs each for Muse, Qwen, Nemotron, MiniMax, HY4). All gates pass (G2 <= 0.2%, G4 84-100%, G4b 18-71%, G5 100%).

## Spend (cap: hard total $230, last $20 untouchable)
dev $8.16 | pilot $30.76 | main $62.53 | TOTAL $101.45

## Failures / fixes
D36 export cell-spec bug (fixed before the first export), D37 reporting fixes (pending S5 now shown as pending; LR CIs, kappa, per-judge BA added). No claims changed.

## ETA
Harsh-judge pass done (4/10 -> fixes applied, D38). Waiting on C and D. Final numbers ~14:00; SUBMISSION_CHECKLIST by 15:30.
