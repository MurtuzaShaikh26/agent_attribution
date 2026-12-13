"""Main run. Usage: python scripts_main.py <winner: H1|H3H6|H4|H5> [--dry]
Guards: prereg.md + analysis/ must be committed with no local changes. Test tasks only. Sized to ~$140 from pilot token usage."""
import asyncio, csv, json, random, subprocess, sys, time, collections
from attrib.budget import Budget, MAIN_TARGET, TOTAL_CAP
from attrib.harness import LLMClient
from attrib.experiments import batch, bank_and_split
from attrib.models import MODELS
from attrib import main_grids as G
winner = sys.argv[1]; dry = "--dry" in sys.argv

def guard():
    tracked = subprocess.run(["git", "ls-files", "prereg.md"], capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "analysis/", "prereg.md", "attrib/"], capture_output=True, text=True).stdout.strip()
    if not tracked: sys.exit("prereg.md not committed")
    if dirty: sys.exit("uncommitted changes in analysis/ prereg.md attrib/:\n" + dirty)

def per_run_tokens():
    """Mean subject-call tokens per pilot run (by model) and mean reader $ per run."""
    tok = collections.defaultdict(lambda: [0, 0, 0]); runs = collections.defaultdict(set); other = 0.0; n = set()
    for r in csv.DictReader(open("runs/cost_ledger.csv")):
        if r.get("phase") != "pilot": continue
        try: p, k, c, usd = int(r["prompt_tok"]), int(r["cached_tok"]), int(r["completion_tok"]), float(r["usd"])
        except (TypeError, ValueError): continue
        rid = r["run_id"]; base = rid[:16]; n.add(base)
        if rid == base: t = tok[r["model"]]; t[0] += p; t[1] += k; t[2] += c; runs[r["model"]].add(base)
        else: other += usd
    avg = [sum(v[i] for v in tok.values()) / sum(len(s) for s in runs.values()) for i in range(3)]
    return avg, other / max(1, len(n))

def est_cost(model, avg, reader_usd, strong=True):
    _, u, cc, o, _ = MODELS[model]; p, k, c = avg
    subj = ((p - k) * u + k * cc + c * o) / 1e6
    strong_usd = 0.0
    if strong:
        sm = "glm-5.3" if "qwen" in model else "qwen-4-max"; _, su, sc, so, _ = MODELS[sm]
        strong_usd = (9000 * su + 300 * so) / 1e6
    return subj * (1.15 if model in ("kimi-k3.1-pro", "muse-spark-open") else 1.0) + reader_usd + strong_usd

if __name__ == "__main__":
    bank, dev, test = bank_and_split()
    grids = {"H1": (G.grid_h1(), G.fix_h1()), "H3H6": (G.grid_h3h6(), []), "H4": (G.grid_h4(), []), "H5": (G.grid_h5(), [])}
    cells, fixcells = grids[winner]
    avg, reader_usd = per_run_tokens()
    cost = {m: est_cost(m, avg, reader_usd) for m in G.ALL8}
    n_tasks = len(test)
    def plan_cost(nt, kimi_nt):
        main = sum(len(cells) * (kimi_nt if m == "kimi-k3.1-pro" else nt) * cost[m] for m in G.ALL8)
        fix = sum(len(fixcells) * min(6, nt) * cost[m] for m in G.FIX5)
        return main + fix
    nt, knt = n_tasks, n_tasks
    while plan_cost(nt, knt) > MAIN_TARGET and knt > 6: knt -= 1          # §12 cut order: Kimi's task count first
    while plan_cost(nt, knt) > MAIN_TARGET and nt > 6: nt -= 1; knt = min(knt, nt)  # then test tasks evenly
    rnd = random.Random(20261214); order = list(test); rnd.shuffle(order)
    tasks, ktasks, ftasks = order[:nt], order[:knt], order[:6]
    plan = {"winner": winner, "avg_subject_tokens": avg, "reader_usd_per_run": reader_usd, "cost_per_run": cost,
            "tasks": tasks, "kimi_tasks": ktasks, "fix_tasks": ftasks, "cells": len(cells), "fix_cells": len(fixcells),
            "n_runs": sum(len(cells) * (len(ktasks) if m == "kimi-k3.1-pro" else len(tasks)) for m in G.ALL8) + len(fixcells) * 6 * len(G.FIX5),
            "est_usd": plan_cost(nt, knt)}
    print(json.dumps(plan, indent=1)); json.dump(plan, open("runs/main_plan.json", "w"), indent=1)
    if dry: sys.exit(0)
    guard()
    jobs = [{"args": (c, bank[t], m, 1)} for m in G.ALL8 for c in cells for t in (ktasks if m == "kimi-k3.1-pro" else tasks)]
    jobs += [{"args": (c, bank[t], m, 1)} for m in G.FIX5 for c in fixcells for t in ftasks]
    rnd.shuffle(jobs)
    b = Budget(TOTAL_CAP, "main"); c = LLMClient(b, concurrency=16)
    import attrib.experiments as E
    orig = E.one
    async def one_strong(*a, **k): return await orig(*a, strong=True, **k)
    E.one = one_strong
    t0 = time.time(); res = asyncio.run(batch(c, "main", jobs, conc=64))
    json.dump(res, open("runs/main_results.json", "w"))
    print(f"runs={len(jobs)} errors={sum(1 for r in res if r and 'error' in r)} skipped={sum(1 for r in res if r and r.get('skipped'))} "
          f"spent_main=${b.spent:.2f} secs={time.time()-t0:.0f}")
