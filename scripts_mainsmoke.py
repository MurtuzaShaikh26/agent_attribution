"""Smoke test of the §9.1 grid + fix cells on DEV tasks and DEV models only (no test tasks, no held-out models)."""
import asyncio, json
from attrib.budget import Budget
from attrib.harness import LLMClient
from attrib.experiments import batch, bank_and_split
from attrib import main_grids as G
import attrib.experiments as E
bank, dev, test = bank_and_split(); b = Budget(15, "dev")
jobs = [{"args": (c, bank[dev[i % 6]], m, 0)} for i, c in enumerate(G.grid_h1() + G.fix_h1()) for m in ("deepseek-v4.1-flash", "glm-5.3-flash")]
orig = E.one
async def one_strong(*a, **k): return await orig(*a, strong=True, **k)
E.one = one_strong
res = asyncio.run(batch(LLMClient(b), "mainsmoke", jobs, conc=48))
json.dump(res, open("runs/mainsmoke_results.json", "w"))
print("runs", len(jobs), "errors", [r for r in res if r and "error" in r][:3], "dev spent", round(b.spent, 2))
