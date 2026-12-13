# STATUS (20:35 IST, Sun 13 Dec)
## NEEDS HUMAN
- **Checkpoint B (optional, not blocking):** real-human pilot runs are ready. See `HUMAN_TASKS.md` for exact commands (H5: 4 runs per operator; H6: 2 review runs each for OP1-OP3). Run them on this machine; never copy the key. If they're not in by ~00:30, H5/H6 get evaluated on LLM data and marked "pending human data".

## Phase
Build plus gates. Harness, sealed tools, 20-task bank (stratified split D9-revised), registers, personas, sources S1-S7/E1/E2, P1/P2, the P1 parser, 3 judge views, quote verification, steer CLI: done. 16 unit tests pass.
Gate batch `gate3` (75 runs): all 75 subject runs finished; reader calls finishing. Also built: pilot metric code (analysis/pilot.py, D16 operationalisation fixed pre-data), coders, G9/G10 checkers, dataset export + G7 validator.

## Gates so far
- G6 sealed: PASS (tests). G7 canary: README/predictions/HUMAN_TASKS carry it; the data export validator is still to build.
- G4 (target action): earlier smoke failed (1/8). Fixed the environment (consistent cue, role statement, D12). Re-checking in gate3.
- G2/G3: GLM judges were truncated by reasoning. Fixed with reasoning_effort=low (D13). Re-checking.
- G1, G5, G8, G9, G10: pending gate3 / later.

## Spend
Dev $1.89 so far. Pilot cap $50, hard total $230 (last $20 untouchable). Measured DeepSeek: ~$0.012/run including readers.

## Runs
Pilot: 0 / 900 planned (25 cells x 6 dev tasks x 3 models x 2 seeds).

## ETA
Pilot start ~22:00 as planned, once the gates pass. Decision ~00:30-01:15.
