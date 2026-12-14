# SUBMISSION CHECKLIST (final, 12:50 IST)
Deadline: Mon 14 Dec 17:29 IST. Target: submit by 16:00.

## Paste into the Apart Google Docs template
| Template section | Source |
|---|---|
| Title, authors (Murtuza Shaikh, Khushi Singh, Ronit Raj) | report/report_draft.md (top) |
| Abstract (150-250 words) | report/report_draft.md, "## Abstract" |
| Introduction ... Discussion | report/report_draft.md sections 1-6 |
| Figures | report/fig_main_effect.png, fig_lr.png, fig_fix.png, fig_early_late.png |
| Appendices A-F | bottom of report/report_draft.md |
Main text limit: 8 pages. Current: abstract 232 words; main text ~2,200 words (~4 pages before figures, ~6 with them).

## Drive folder
- report/card.md (calibration card)
- data/attribution_events.jsonl + data/README.md
- code: `submission/code.zip` (already built from git: attrib/, analysis/, tests/, scripts, prereg, decisions; no .env, no raw logs; key grep clean)

## Before submitting
- [x] S5 cut-off applied at 12:30 (D41/D42): 4 runs analysed; H1 overall + H8 reported inconclusive (underpowered). Report regenerated.
- [ ] (Optional) Labels (Checkpoint D): if `labels/completed_A.csv` appears, ask Claude to run `python -m analysis.validate_labels`; otherwise it stays a listed limitation
- [ ] Fill in the related-work references (placeholder in report_draft.md); do not cite anything you haven't checked
- [ ] Key grep clean (Fireworks key prefix + first 8 key chars; see §0 of the brief)
- [ ] Repo still PRIVATE; nothing public
