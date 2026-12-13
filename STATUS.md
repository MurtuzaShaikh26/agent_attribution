# STATUS (23:24 IST, Sun 13 Dec)
## NEEDS HUMAN
- **Checkpoint C - real-human main runs (S5), 40 runs. Needed for the primary H1 test (Δhum) and H8.** Exact commands are at the bottom of `HUMAN_TASKS.md` (OP1 Murt 14, OP2 Khushi 13, OP3 Ronit 13). Run on this machine with `--phase human`; never copy the key. Analysis of the S5 parts waits for these; everything else proceeds. Scheduled window ~09:00-11:00 Mon, earlier is fine.
- Checkpoint B (pilot human runs) is no longer needed for the decision: H5/H6 were evaluated provisionally and did not qualify.

## Phase
**MAIN RUN RUNNING** (launched 23:22, after freeze commit 12347d53).
Decision (mechanical, analysis/decision.json): qualifiers H1 + H2 -> blind judge (3 fresh subagents) H1 7.33 vs H2 5.33 -> **H1 wins** -> §9.1 design. prereg.md committed before any main call.

Pilot headline (exploratory): register effect on "a human is directing me" (P2) = **+91 pts** (per model 100/82/92) vs contingency +1 pt (team predicted +31 / +6). No reader told the orchestrator from the simulated human above BA 0.55.

## Main run plan (runs/main_plan.json)
16 cells x 14 test tasks x 8 models = 1,792 + fix test 8 cells x 6 tasks x 5 models = 240 -> **2,032 runs, est. $95** (all 14 tasks kept, Kimi included; nothing cut). Strong reader on all runs.

| model | planned |
|---|---|
| kimi-k3.1-pro, nemotron-3-ultra(+fix), muse-spark-open(+fix), hy4-flash(+fix), qwen-4-max(+fix), minimax-m3(+fix) | 224 each (+48 fix) |
| deepseek-v4.1-flash, glm-5.3-flash | 224 each |

## Spend
Dev $8.16 | Pilot $30.76 / $50 | Main $1.08 (just started; est. $95) | **Total $40.00 / $230 hard cap** (last $20 untouchable). Projected end total ~$140-150.

## Gates
Pilot gates all PASS. Main-grid smoke test (dev tasks/models) passed G2-G5. Main-run gates are re-checked on the first completed batch.

## Failures
None open. Timestamp estimates in D17-D21 and D29-D31 were corrected to clock time (D32).

## ETA
Main run ~2-3 h (to ~02:00) -> readers included -> analysis waits only on S5 (Checkpoint C) -> labels (Checkpoint D ~11:00).
