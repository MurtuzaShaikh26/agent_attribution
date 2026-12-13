import asyncio, json, sys, time
from attrib.budget import Budget
from attrib.harness import LLMClient
from attrib.experiments import PILOT_CELLS, PILOT_MODELS, batch, bank_and_split
phase = sys.argv[1]; off = int(sys.argv[2]) if len(sys.argv) > 2 else 0
models = sys.argv[3].split(",") if len(sys.argv) > 3 else PILOT_MODELS
b = Budget(10, "dev"); bank, dev, test = bank_and_split()
cells = [c for v in PILOT_CELLS.values() for c in v]
jobs = [{"args": (c, bank[dev[(i + off) % 6]], m, 0)} for i, c in enumerate(cells) for m in models]
t0 = time.time(); s0 = b.total_spent()
res = asyncio.run(batch(LLMClient(b), phase, jobs, conc=30))
json.dump(res, open(f"runs/{phase}_results.json", "w"))
print(f"runs={len(jobs)} errors={sum(1 for r in res if r and 'error' in r)} spent=${b.total_spent()-s0:.3f} secs={time.time()-t0:.0f}")
