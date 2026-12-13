# DECISIONS
- D1: Model IDs resolved from Fireworks /models (all 8 support tools); see attrib/models.py. Base (non-spot) models used to match the price table.
- D2: Git repo initialised locally in the working dir; remote `origin` = github.com/MurtuzaShaikh26/agent_attribution (push needs your git credentials, not verified yet).
- D3: runs/raw/ is gitignored (raw transcripts may be large); dataset export goes to data/ instead. Revisit if you want raw logs committed.
- D4: User stated "hard cap is 250 dollars". Interpreted as FIREWORKS_BALANCE_USD=250. Per §1 total cap = min(175, 0.95*250=237.5) = $175; pilot cap $30. Raising spend toward $250 would be a Checkpoint E decision (user must say so explicitly). Unspent headroom = safety margin.
- D5: predictions.md committed verbatim (Checkpoint A cleared).
- D6 (Checkpoint E, user-approved): sprint budget $250 (BALANCE=250). Pilot cap $50 with 2 seeds per (cell,task,model) -> doubles §7 pilot counts. Main run 1 seed, sized ~$140 from measured pilot $/run. Strong-reader check runs on ALL main runs. Hard total cap $230; last $20 untouchable without asking. Supersedes D4. Stop launching at 90% of any cap.
- D7: User is away; proceed autonomously. Hourly STATUS.md overwrite + push. If real-human pilot data absent at decision time, evaluate H5/H6 provisionally ("pending human data").
- Verified: Fireworks completion_tokens includes reasoning tokens; guard bills them at output price (test_reasoning_tokens_billed_as_output).
- D8: Harness is custom (attrib/harness.py), not Inspect: a minimal loop was faster and keeps token accounting/blinding under our control; allowed by §3.1 fallback. Tests run with python (not -I) since deps are user-site.
