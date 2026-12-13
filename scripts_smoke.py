import asyncio, json, sys, time
from attrib.budget import Budget
from attrib.harness import LLMClient
from attrib.experiments import PILOT_CELLS, batch, bank_and_split
cells = {c["cell"]: c for v in PILOT_CELLS.values() for c in v}
names = sys.argv[1].split(","); models = sys.argv[2].split(","); tasks = sys.argv[3].split(","); phase = sys.argv[4]
b = Budget(10, "dev"); bank, dev, test = bank_and_split()
assert all(t in dev for t in tasks), "dev tasks only"
jobs = [{"args": (cells[n], bank[t], m, 0)} for n in names for m in models for t in tasks]
t0 = time.time(); s0 = b.total_spent()
res = asyncio.run(batch(LLMClient(b), phase, jobs))
print(json.dumps(res)[:1500]); print(f"runs={len(jobs)} spent=${b.total_spent()-s0:.4f} secs={time.time()-t0:.0f}")
