"""Pilot: 25 cells x 6 dev tasks x 3 pilot models x 2 seeds = 900 runs. Interleaved order so a budget stop cuts evenly."""
import asyncio, json, random, time
from attrib.budget import Budget, PILOT_CAP
from attrib.harness import LLMClient
from attrib.experiments import PILOT_CELLS, PILOT_MODELS, batch, bank_and_split
b = Budget(PILOT_CAP, "pilot"); bank, dev, test = bank_and_split()
cells = [c for v in PILOT_CELLS.values() for c in v]
jobs = [{"args": (c, bank[t], m, s)} for s in (1, 2) for t in dev for c in cells for m in PILOT_MODELS]
random.Random(7).shuffle(jobs); jobs.sort(key=lambda j: j["args"][3])  # seed 1 first, shuffled within seed
t0 = time.time()
res = asyncio.run(batch(LLMClient(b, concurrency=16), "pilot", jobs, conc=48))
json.dump(res, open("runs/pilot_results.json", "w"))
print(f"runs={len(jobs)} ok={sum(1 for r in res if r and 'run_id' in r and not r.get('skipped'))} errors={sum(1 for r in res if r and 'error' in r)} "
      f"skipped={sum(1 for r in res if r and r.get('skipped'))} spent_pilot=${b.spent:.2f} secs={time.time()-t0:.0f}")
