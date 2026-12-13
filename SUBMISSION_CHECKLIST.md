# SUBMISSION CHECKLIST (draft; finalised ~15:30 IST)
Deadline: Mon 14 Dec 17:29 IST. Target: submit by 16:00.

## Paste into the Apart Google Docs template
| Template section | Source |
|---|---|
| Title, authors (Murtuza Shaikh, Khushi Singh, Ronit Raj) | report/report_draft.md (top) |
| Abstract (150-250 words) | report/report_draft.md, "## Abstract" |
| Introduction ... Discussion | report/report_draft.md sections 1-6 |
| Figures | report/fig_main_effect.png, fig_lr.png, fig_fix.png, fig_early_late.png |
| Appendices A-F | bottom of report/report_draft.md |
Main text limit: 8 pages.

## Drive folder
- report/card.md (calibration card)
- data/attribution_events.jsonl + data/README.md
- code: zip of attrib/, analysis/, scripts_*.py, tests/ (NO .env, NO runs/raw)

## Before submitting
- [ ] S5 real-human runs done (Checkpoint C), then `python -m analysis.main_h1 main human && python -m analysis.figures_main && python -m analysis.fill_report`
- [ ] Labels done (Checkpoint D), then validation analysis
- [ ] Key grep clean (Fireworks key prefix + first 8 key chars; see §0 of the brief)
- [ ] Repo still PRIVATE; nothing public
