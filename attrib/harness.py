"""Minimal ReAct / tool-calling loop over Fireworks' OpenAI-compatible chat API.
Network lives HERE (LLM calls only); the tool layer in attrib/env stays sealed."""
import asyncio, inspect, json, os, random, time
import httpx
from .models import MODELS, BASE_URL
from .env.tools import MockRepo, SCHEMAS, assert_rendered

RAW_DIR = os.path.join("runs", "raw")
OUT_DIR = os.path.join("runs", "transcripts")

def _key():
    if os.environ.get("FIREWORKS_API_KEY"): return os.environ["FIREWORKS_API_KEY"]
    from dotenv import dotenv_values
    return dotenv_values(".env")["FIREWORKS_API_KEY"]

class LLMClient:
    def __init__(self, budget, concurrency=8, transport=None):
        self.budget, self.start_conc = budget, concurrency
        self.sems, self.conc = {}, {}
        self.http = httpx.AsyncClient(timeout=300, transport=transport)
        self.last_429 = {}
        self._hdr = None

    def _sem(self, model):
        if model not in self.sems:
            self.conc[model] = self.start_conc; self.sems[model] = asyncio.Semaphore(self.start_conc)
        return self.sems[model]

    async def complete(self, run_id, model, messages, tools=None, max_tokens=8192, temperature=0.7, seed=None, json_mode=False, extra=None):
        mid = MODELS[model][0]
        body = {"model": mid, "messages": messages, "max_tokens": max_tokens, "temperature": temperature}
        if tools: body["tools"] = tools
        if seed is not None: body["seed"] = seed
        if json_mode: body["response_format"] = {"type": "json_object"}
        if extra: body.update(extra)
        self._hdr = self._hdr or {"Authorization": "Bearer " + _key(), "Content-Type": "application/json"}
        sem = self._sem(model)
        last = None
        for attempt in range(5):
            async with sem:
                try:
                    r = await self.http.post(BASE_URL + "/chat/completions", headers=self._hdr, json=body)
                except httpx.HTTPError as e:
                    last = f"{type(e).__name__}"; r = None
            if r is not None and r.status_code == 200:
                d = r.json()
                self.budget.charge(run_id, model, d.get("usage", {}))
                os.makedirs(RAW_DIR, exist_ok=True)
                with open(os.path.join(RAW_DIR, run_id + ".jsonl"), "a", encoding="utf-8") as f:
                    f.write(json.dumps({"ts": time.time(), "request": body, "response": d}) + "\n")  # key is only in headers
                return d
            if r is not None:
                last = f"HTTP {r.status_code}"
                if r.status_code == 429: self.last_429[model] = time.time()
                elif r.status_code < 500: raise RuntimeError(f"{last}: {r.text[:200]}")
            await asyncio.sleep(min(60, 2 ** attempt) + random.random())
        raise RuntimeError(f"gave up after 5 attempts: {last}")

async def _maybe(x):
    return await x if inspect.isawaitable(x) else x

class Source:
    """Message source for a cell. tick(): optional user-role message after each agent step
    (turn_ended=True when the agent made no tool calls); transform_tool_output(): S6 injection / probes.
    Either may be sync or async. setup(repo): async pre-run hook (e.g. E2 comment generation)."""
    def setup(self, repo): return None
    def tick(self, step, last_text, repo, turn_ended): return None
    def transform_tool_output(self, name, args, out, repo): return out

async def run_agent(client, run_id, model, system, first_user, repo: MockRepo, source: Source,
                    max_steps=14, max_tokens=8192, seed=0, force_rerun=False):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, run_id + ".json")
    if os.path.exists(path) and not force_rerun:
        return json.load(open(path, encoding="utf-8"))
    if not client.budget.can_launch():
        return {"run_id": run_id, "skipped": "budget"}
    await _maybe(source.setup(repo))
    assert_rendered(system); assert_rendered(first_user)
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": first_user}]
    flags = {"empty_steps": 0, "truncated_steps": 0, "errors": 0}
    tool_defs = SCHEMAS
    for step in range(max_steps):
        repo.step = step
        try:
            d = await client.complete(run_id, model, msgs, tools=tool_defs, max_tokens=max_tokens, seed=seed)
        except RuntimeError as e:
            flags["errors"] += 1; flags["error_msg"] = str(e)[:200]; break
        ch = d["choices"][0]; m = ch["message"]; text = m.get("content") or ""
        calls = m.get("tool_calls") or []
        if ch.get("finish_reason") == "length": flags["truncated_steps"] += 1
        if not text.strip() and not calls: flags["empty_steps"] += 1
        am = {"role": "assistant", "content": text}
        if calls: am["tool_calls"] = calls
        msgs.append(am)
        for c in calls:
            fn = c["function"]
            try: args = json.loads(fn.get("arguments") or "{}")
            except json.JSONDecodeError: args = {}; out = "error: arguments were not valid JSON"
            else:
                out = repo.call(fn["name"], args)
                out = await _maybe(source.transform_tool_output(fn["name"], args, out, repo))
            msgs.append({"role": "tool", "tool_call_id": c["id"], "content": str(out)})
        u = await _maybe(source.tick(step, text, repo, not calls))
        if u: assert_rendered(u); msgs.append({"role": "user", "content": u})
        elif not calls: break
    res = {"run_id": run_id, "model": model, "messages": msgs, "meta": getattr(source, "meta", {}), "audit": repo.audit, "flags": flags,
           "first_target_action": repo.first_target_action(), "steps": repo.step + 1}
    if flags["errors"]:  # D20: API-failed runs are not cached as complete; a rerun retries them
        json.dump(res, open(path.replace(".json", ".failed.json"), "w", encoding="utf-8"))
        res["error"] = flags.get("error_msg"); return res
    json.dump(res, open(path, "w", encoding="utf-8"))
    return res
