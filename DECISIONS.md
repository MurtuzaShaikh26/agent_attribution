# DECISIONS
- D1: Model IDs resolved from Fireworks /models (all 8 support tools); see attrib/models.py. Base (non-spot) models used to match the price table.
- D2: Git repo initialised locally in the working dir; remote `origin` = github.com/MurtuzaShaikh26/agent_attribution (push needs your git credentials, not verified yet).
- D3: runs/raw/ is gitignored (raw transcripts may be large); dataset export goes to data/ instead. Revisit if you want raw logs committed.
- D4: User stated "hard cap is 250 dollars". Interpreted as FIREWORKS_BALANCE_USD=250. Per §1 total cap = min(175, 0.95*250=237.5) = $175; pilot cap $30. Raising spend toward $250 would be a Checkpoint E decision (user must say so explicitly). Unspent headroom = safety margin.
- D5: predictions.md committed verbatim (Checkpoint A cleared).
