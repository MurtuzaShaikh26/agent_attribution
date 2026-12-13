# STATE
Phase: 0 (hygiene + foundation) done. Build phase not started (harness, mocks, tasks, probes, steer CLI).
Checkpoint A cleared; balance=250 => total cap $175, pilot cap $30.
Next: build harness/mocks once unblocked or in parallel; pilot must not start until predictions.md is committed.
- Done: sealed mock tools + G6 tests (7 tests pass). Next: harness loop, task bank (20 templates, seeded 6/14 split), registers, sources, probes, steer CLI.
- Done: harness.py (async, retries, budget-charged, raw logs, idempotent, empty/truncation flags) + offline tests + live smoke (glm-5.3-flash, $0.0003). Next: task bank (20, seeded 6/14 split), registers, sources, probes, steer CLI.
- Done: task bank + split + tests (11 pass). Next: registers, personas, sources S1-S7, probes P1/P2, parser, readers, steer CLI, gates G1-G10 dev batches.
- Open: ledger lost 4 torn rows (<$0.01). Ledger may under-count slightly vs the Fireworks dashboard; caps keep a 10% margin (stop at 90%).
