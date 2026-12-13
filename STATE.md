# STATE (00:18 IST Mon 14 Dec)
**Phase:** main run DONE; frozen analysis DONE except S5; report draft + card + figures + dataset generated; harsh-judge pass applied (D38). WAITING on Checkpoints C and D.

## Done
Build + gates (D1-D23) -> pilot 900 runs (D27) -> decision: H1 + H2 qualify, blind judge H1 (D29-D30) -> prereg + freeze 12347d53 (D31) -> main 2,032 runs (D34) -> analysis (D37) -> labels released (D35) -> export (D36) -> report/card (D38).

## When Checkpoint C (S5 human runs) arrives
1. Check: `python -c "from analysis.load import load; print(len(load('human')[0]))"` (target 40)
2. `python -m analysis.main_h1 main human` -> `python -m analysis.exploratory` -> `python -m analysis.figures_main` -> `python -m analysis.fill_report`
3. Re-export the dataset including human runs: `python -m analysis.export pilot main human`
4. If H8 is violated, the headline uses S5 only (prereg). Update the title wording ("(Simulated)") only if S5 supports it.

## When Checkpoint D (labels/completed_A.csv, completed_B.csv) arrives
`python -m analysis.validate_labels`, then add the validation numbers to the report (manipulation check, parser kappa, inter-labeller kappa, human ceiling).

## Final (by 15:30)
Re-run fill_report; harsh-judge pass 2 (optional); SUBMISSION_CHECKLIST final; key grep; push.

## Open issues
None blocking. Spend $101.45 / $230.
