# STATUS (17:18 IST, Mon 14 Dec)
## NEEDS HUMAN
1. **Submit now (hard deadline 17:29 IST):** Google Doc paste-in (re-copy the "Exploratory (D44)" paragraph from report/report_draft.md), upload the rebuilt submission/code.zip + data/attribution_events.jsonl + data/README.md to Drive, submit. See SUBMISSION_CHECKLIST.md.
2. Second label sheet (A2) excluded (D45 superseded): not independent; in labels/excluded/. One labeller remains a limitation.

**Cut-off (D41):** frozen S5 set = 4 analysed runs; H1 part 2 and H8 reported as inconclusive (underpowered). No claim or threshold changed.

## Phase
**Final; submission pending (human).** Checkpoint D done with sheet A only (D43). Exploratory real-human extension (D44/D46): 16 valid real-human runs from 1 operator (6 frozen-phase + 10 human_x, commit edde197). P2 says "live human": human register 8/8 real vs 93% simulated (S4); template register 2/8 real vs 0% simulated. Exploratory only; pre-registered results unchanged. Report, card and code.zip regenerated.

## Pre-registered results (held-out tasks, 8 models)
- **H1 primary, part 1: SUPPORTED.** Δreg-Δcont CI excludes 0 in **6/6** test models. Register effect **+89.1 pts [84.6, 92.6]** (untouched 4: +91.8), contingency **-2.2 [-5.0, 0.5]**. Part 2 (vs real human): inconclusive, underpowered (4 S5 runs; Δreg-Δhum +43.2 [-6.1, 93.9]). H8 inconclusive.
- H3 supported, H5 supported, H9 supported. H2, H4, H6, H7 not supported (details in report). H8 inconclusive (underpowered).
- LR for P1 "a human is directing me": preregistered mix 0.76 [0.68, 0.85]; exploratory natural mix 1.14 overall, 1.08 after casual messages, 13.3 after template-style messages. Sender tags +42 pts BA; forged tags erase it.

## Runs per model
Main: 224 per model x 8 (+48 fix runs each for Muse, Qwen, Nemotron, MiniMax, HY4). All gates pass (G2 <= 0.2%, G4 84-100%, G4b 18-71%, G5 100%).

## Spend (cap: hard total $230, last $20 untouchable; pilot cap $50)
dev $8.16 | pilot $30.76 | main $62.53 | human $0.43 | human_x $0.32 | TOTAL $102.20 (44% of hard cap). No runs in flight.

## Failures / fixes
D36 export cell-spec bug (fixed before the first export), D37 reporting fixes, D46 one post-cut-off run started with --phase human relabelled human_x (frozen set unchanged) (pending S5 now shown as pending; LR CIs, kappa, per-judge BA added). No claims changed.

## ETA
All agent-side work done. Only the human submission steps remain (by 17:29 IST).
