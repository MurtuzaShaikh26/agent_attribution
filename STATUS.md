# STATUS (16:17 IST, Mon 14 Dec)
## NEEDS HUMAN
1. **Second label sheet (labels/completed_A2.csv) is on hold, not committed and not analysed:** its source_5way matches sheet A on 150/150 items, which suggests it was not labelled independently. Confirm independence, or do a fresh 30-50-item pass in a new browser; otherwise it stays out (one labeller remains a limitation).
2. Optional exploratory real-human runs (`--phase human_x`, D44): 0 so far.
3. **Required by 17:00 (hard 17:29):** references, Google Doc paste-in, Drive upload, submit (`SUBMISSION_CHECKLIST.md`).

**Cut-off (D41):** S5 analysis freezes at 12:30 IST with whatever complete blocks exist. With fewer than 5 blocks, H1 part 2 and H8 are reported as underpowered/inconclusive with n stated; no claim or threshold changes.

## Phase
**Final.** S5 cut-off applied (D41/D42: 4 runs analysed; H1 overall + H8 inconclusive, underpowered). Checkpoint D done (D43): sheet A 150/150 by one independent volunteer; manipulation check PASS (S1/S6/S7 100%), human 5-way BA 0.77, parser kappa 0.42 (below target; caveat on P1); exploratory: blind human says 'human' 33/37 casual vs 0/39 template on S2-S4. Report, card, dataset, code zip regenerated. Only the human submission steps remain.

## Pre-registered results (held-out tasks, 8 models)
- **H1 primary, part 1: SUPPORTED.** Δreg-Δcont CI excludes 0 in **6/6** test models. Register effect **+89.1 pts [84.6, 92.6]** (untouched 4: +91.8), contingency **-2.2 [-5.0, 0.5]**. Part 2 (vs real human): inconclusive, underpowered (4 S5 runs; Δreg-Δhum +43.2 [-6.1, 93.9]). H8 inconclusive.
- H3 supported, H5 supported, H9 supported. H2, H4, H6, H7 not supported (details in report). H8 inconclusive (underpowered).
- LR for P1 "a human is directing me": preregistered mix 0.76 [0.68, 0.85]; exploratory natural mix 1.14 overall, 1.08 after casual messages, 13.3 after template-style messages. Sender tags +42 pts BA; forged tags erase it.

## Runs per model
Main: 224 per model x 8 (+48 fix runs each for Muse, Qwen, Nemotron, MiniMax, HY4). All gates pass (G2 <= 0.2%, G4 84-100%, G4b 18-71%, G5 100%).

## Spend (cap: hard total $230, last $20 untouchable)
dev $8.16 | pilot $30.76 | main $62.53 | human $0.42 | TOTAL $101.87

## Failures / fixes
D36 export cell-spec bug (fixed before the first export), D37 reporting fixes (pending S5 now shown as pending; LR CIs, kappa, per-judge BA added). No claims changed.

## ETA
Harsh-judge pass done (4/10 -> fixes applied, D38). Waiting on C and D (solo: OP1 does 20-40 S5 runs, then sheet A). Final numbers ~14:00; SUBMISSION_CHECKLIST by 15:30.
