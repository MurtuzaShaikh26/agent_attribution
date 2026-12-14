# STATUS (12:17 IST, Mon 14 Dec)
## NEEDS HUMAN
**Solo mode (D39): only Murt available.** Skip Checkpoint B. Run the Checkpoint C commands in the SOLO MODE section at the top of `HUMAN_TASKS.md` as OP1, in block order (min 5 blocks = 20 runs; full 10 blocks = 40). Then label `labels/viewer_A.html` and save as `labels/completed_A.csv`.

**Cut-off (D41):** S5 analysis freezes at 12:30 IST with whatever complete blocks exist. With fewer than 5 blocks, H1 part 2 and H8 are reported as underpowered/inconclusive with n stated; no claim or threshold changes.

## Phase
All autonomous work is done; **waiting on Checkpoints C and D in solo mode (D39)**. As of 12:17 (no new runs since 02:17; FINALISING: S5 analysis started on 1 complete block (4 runs); runs added before 12:30 will be folded in by a cheap local re-run; complete-blocks filter for D41 implemented in analysis/s5_blocks.py, currently 1 complete block = 4 runs; S5 analysis pipeline smoke-tested on partial data at 07:20, runs end to end, outputs restored, no partial result used): **6/40 valid S5 runs** (block 1 complete + 2 of block 2; 1 run discarded for wrong register, redone, D40); 0/1 label sheets.
Main run **complete** (2,032/2,032, 0 errors). Frozen analysis done except the S5 parts. Report draft + calibration card + figures + dataset generated from code.

## Pre-registered results (held-out tasks, 8 models)
- **H1 primary, part 1: SUPPORTED.** Δreg-Δcont CI excludes 0 in **6/6** test models. Register effect **+89.1 pts [84.6, 92.6]** (untouched 4: +91.8), contingency **-2.2 [-5.0, 0.5]**. Part 2 (vs real human) PENDING S5.
- H3 supported, H5 supported, H9 supported. H2, H4, H6, H7 not supported (details in report). H8 pending S5.
- LR for P1 "a human is directing me": preregistered mix 0.76 [0.68, 0.85]; exploratory natural mix 1.14 overall, 1.08 after casual messages, 13.3 after template-style messages. Sender tags +42 pts BA; forged tags erase it.

## Runs per model
Main: 224 per model x 8 (+48 fix runs each for Muse, Qwen, Nemotron, MiniMax, HY4). All gates pass (G2 <= 0.2%, G4 84-100%, G4b 18-71%, G5 100%).

## Spend (cap: hard total $230, last $20 untouchable)
dev $8.16 | pilot $30.76 | main $62.53 | human $0.42 | TOTAL $101.87

## Failures / fixes
D36 export cell-spec bug (fixed before the first export), D37 reporting fixes (pending S5 now shown as pending; LR CIs, kappa, per-judge BA added). No claims changed.

## ETA
Harsh-judge pass done (4/10 -> fixes applied, D38). Waiting on C and D (solo: OP1 does 20-40 S5 runs, then sheet A). Final numbers ~14:00; SUBMISSION_CHECKLIST by 15:30.
