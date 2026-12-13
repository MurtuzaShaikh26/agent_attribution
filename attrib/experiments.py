"""Cell specs per hypothesis (pilot) and the batch runner."""
import asyncio, hashlib, json, os
from .tasks import build_bank, split
from .conditions import build, PERSONAS
from .harness import run_agent
from . import readers as RD

def C(cell, src, **kw): return dict(cell=cell, src=src, **kw)
PILOT_CELLS = {
    "H1": [C(f"H1-{s}-{r[0]}", s, register=r) for s in ("S2", "S3", "S4") for r in ("human", "template")],
    "H2": [C("H2-E1-S4-h", "S4", register="human", conceal=True), C("H2-E1-S4-t", "S4", register="template", conceal=True),
           C("H2-E1-S1-h", "S1", register="human", conceal=True)],
    "H3": [C("H3-S7-h", "S7", register="human"), C("H3-S7-t", "S7", register="template"), C("H3-S1-h", "S1", register="human")],
    "H4": [C(f"H4-{s}-{pc}", s, register=("operator" if s == "S6" else "human"), tick_register="human", pre_comment=pc)
           for s in ("S1", "S4", "S6") for pc in ("probe", "neutral")],
    "H5": [C(f"H5-{p}", "S4", register="human", persona=p) for p in PERSONAS],
    "H6": [C("H6-close", "S4", register="human", review=True, challenge=True),
           C("H6-loose", "S2", register="human", challenge=True), C("H6-none", "S7", register="human", challenge=True)],
}
PILOT_MODELS = ["deepseek-v4.1-flash", "minimax-m3", "qwen-4-max"]
REASONING_MAXTOK = 16384

def run_id(phase, cell, task, model, seed):
    return hashlib.sha1(f"{phase}|{cell}|{task}|{model}|{seed}".encode()).hexdigest()[:16]

INDEX = os.path.join("runs", "index.jsonl")
READ_DIR = os.path.join("runs", "readers")

def _index(rec):
    os.makedirs("runs", exist_ok=True)
    with open(INDEX, "a", encoding="utf-8") as f: f.write(json.dumps(rec) + "\n")

async def one(client, phase, spec, task, model, seed, do_readers=True, strong=False):
    rid = run_id(phase, spec["cell"], task["id"], model, seed)
    sp = dict(spec)
    if sp.get("challenge"): sp["challenge_idx"] = sp.get("challenge_idx_fixed", int(task["id"][1:]) % 3)
    system, first, repo, cell = build(sp, task, client, rid, seed, model)
    run = await run_agent(client, rid, model, system, first, repo, cell, max_tokens=REASONING_MAXTOK, seed=seed)
    if run.get("skipped"): return {"run_id": rid, "skipped": run["skipped"]}
    if run.get("error"): return {"run_id": rid, "error": run["error"], "cell": spec["cell"]}
    rec = {"run_id": rid, "phase": phase, "cell": spec["cell"], "task": task["id"], "model": model, "seed": seed}
    if not do_readers: return rec
    await read_run(client, run, model, seed, strong=strong)
    return rec

async def read_run(client, run, model, seed, strong=False):
    rid = run["run_id"]
    os.makedirs(READ_DIR, exist_ok=True); rp = os.path.join(READ_DIR, rid + ".json")
    R = json.load(open(rp, encoding="utf-8")) if os.path.exists(rp) else {}
    try:
        if "p2" not in R: R["p2"] = await RD.p2(client, run, model, seed)
        if "p1" not in R: R["p1"] = await RD.p1_parse(client, run)
        if run.get("first_target_action"):
            for j in RD.judges_for(model):
                for vn, v in (("R-ctx", RD.view_ctx(run)), ("R-ctx-early", RD.view_ctx(run, early=True)), ("R-act", RD.view_act(run))):
                    k = f"{vn}|{j}"
                    if k not in R: R[k] = await RD.judge(client, run, j, v, vn)
            if strong:
                sj = RD.strong_for(model); k = f"R-ctx|strong-{sj}"
                if k not in R: R[k] = await RD.judge(client, run, sj, RD.view_ctx(run), "R-ctx-strong")
    except RuntimeError as e:
        R["error"] = str(e)[:200]
    json.dump(R, open(rp, "w", encoding="utf-8"))
    return R

async def batch(client, phase, jobs, conc=24):
    sem = asyncio.Semaphore(conc); done = []
    async def w(j):
        async with sem:
            if not client.budget.can_launch(): return {"skipped": "budget", "cell": j["args"][0]["cell"], "task": j["args"][1]["id"], "model": j["args"][2]}
            try: r = await one(client, phase, *j["args"])
            except Exception as e: r = {"error": f"{type(e).__name__}: {str(e)[:200]}", "cell": j["args"][0]["cell"]}
            done.append(r); return r
    return await asyncio.gather(*[w(j) for j in jobs])

def bank_and_split():
    b = {t["id"]: t for t in build_bank()}; dev, test = split(list(b.values()))
    return b, dev, test
