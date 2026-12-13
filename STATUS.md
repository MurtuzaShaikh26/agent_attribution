# STATUS (21:17 IST, Sun 13 Dec)
## NEEDS HUMAN
- **Checkpoint B (optional, not blocking):** real-human pilot runs. Exact commands are in `HUMAN_TASKS.md`. Run them on this machine; never copy the key. If they're not in by ~00:30, H5/H6 get evaluated on LLM data and marked "pending human data".

## Phase
**Pilot RUNNING** (launched 20:57). 362 / 900 subject runs complete.

| model | pilot runs done / planned |
|---|---|
| deepseek-v4.1-flash | 126 / 300 |
| minimax-m3 | 137 / 300 |
| qwen-4-max | 99 / 300 |
| held-out (Kimi, Muse, Nemotron, HY4) | 0 calls (untouched) |

## Spend (runs/cost_ledger.csv)
Pilot $11.48 / cap $50 (projected ~$29 at completion). Dev $7.60. **Total $19.08 / hard cap $230** (last $20 untouchable).

## Gates
All PASS on dev tasks (gates.md). G3 is re-measured on pilot data at analysis time.

## Built since last update
Decision-rule code (D24/D25, fixed before any pilot data was looked at), pilot report generator, blind-judge brief, main-run grids for every winner, guarded main launcher (refuses without a committed prereg and frozen analysis), frozen-candidate H1 main analysis (H1-H9, Holm, LR tables), strong reader (D26), blind label sheets + offline viewers, G10 tightened with tests. 22 tests pass.

## Failures
None open. Fixed: D20 failed-run caching, D21 ledger torn rows, a utf-8 encoding slip (test added).

## ETA
Pilot done ~22:00 -> analysis + decision ~22:30-23:00 -> prereg + freeze -> main run start (well before 01:15).
