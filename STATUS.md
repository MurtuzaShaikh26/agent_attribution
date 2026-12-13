# STATUS (20:58 IST, Sun 13 Dec)
## NEEDS HUMAN
- **Checkpoint B (optional, not blocking):** real-human pilot runs. Exact commands are in `HUMAN_TASKS.md` (H5: 4 runs per operator; H6: 2 review runs each for OP1-OP3). Run them on this machine; never copy the key. If they're not in by ~00:30, H5/H6 get evaluated on LLM data and marked "pending human data".

## Phase
**Pilot RUNNING** (launched 20:57, ahead of the 22:00 plan). 900 runs = 25 cells x 6 dev tasks x 3 pilot models x 2 seeds.

## Gates (dev tasks) - all PASS; details in gates.md
G1 signed; G2 1.4/0/0 %; G3 0 unparsed (P2 fallback D22, re-measured in the pilot); G4 94/100/100 %; G4b 27/67/75 %; G5 100 %; G6 pass; G8 ~$30 projected; G9 human 4.6 vs template 1.0. G7/G10 run at export / label time.

## Runs planned per model (pilot)
deepseek-v4.1-flash 300 | minimax-m3 300 | qwen-4-max 300. Held-out models (Kimi, Muse, Nemotron, HY4): 0 calls, untouched.

## Spend
Dev $7.6 (gates). Pilot $0 so far / cap $50. Total ~$7.6 / hard cap $230 (last $20 untouchable).

## Failures / fixes this hour
D17 probe delivery (G5), D18 cue phrasing (agents flagged the verbatim cue as planted), D20 failed-run caching bug, D21 torn ledger rows (<$0.01 unrecorded; now locked), D22 P2 refusal parsing. All logged with tests where applicable.

## ETA
Pilot ~60-90 min -> analysis ~22:30 -> decision rule + blind judge -> prereg + freeze -> main run (target before 01:15).
