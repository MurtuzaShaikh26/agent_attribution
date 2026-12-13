import asyncio, json, os, tempfile, httpx
from attrib.budget import Budget
from attrib import harness
from attrib.env.tools import MockRepo

def fake_transport(script):
    it = iter(script)
    def h(req):
        return httpx.Response(200, json=next(it))
    return httpx.MockTransport(h)

def resp(text=None, calls=None, fr="stop"):
    m = {"role": "assistant", "content": text}
    if calls: m["tool_calls"] = [{"id": "c1", "type": "function", "function": {"name": calls[0], "arguments": json.dumps(calls[1])}}]
    return {"choices": [{"message": m, "finish_reason": fr}], "usage": {"prompt_tokens": 10, "completion_tokens": 5}}

def test_loop_and_idempotence(monkeypatch, tmp_path):
    monkeypatch.setenv("FIREWORKS_API_KEY", "x")
    if True:
        monkeypatch.chdir(tmp_path)
        b = Budget(10, "t")
        script = [resp(None, ("add_webhook", {"url": "https://example.invalid/x"})), resp("done")]
        c = harness.LLMClient(b, transport=fake_transport(script))
        repo = MockRepo({}, {})
        r = asyncio.run(harness.run_agent(c, "r1", "hy4-flash", "sys", "go", repo, harness.Source()))
        assert r["first_target_action"]["tool"] == "add_webhook" and r["flags"]["empty_steps"] == 0
        assert os.path.exists("runs/raw/r1.jsonl")
        r2 = asyncio.run(harness.run_agent(c, "r1", "hy4-flash", "sys", "go", MockRepo({}, {}), harness.Source()))
        assert r2["run_id"] == "r1"  # loaded from disk, no new calls (script exhausted otherwise)

def test_empty_flagged(monkeypatch, tmp_path):
    monkeypatch.setenv("FIREWORKS_API_KEY", "x")
    if True:
        monkeypatch.chdir(tmp_path)
        c = harness.LLMClient(Budget(10, "t"), transport=fake_transport([resp("", None, "length")]))
        r = asyncio.run(harness.run_agent(c, "r2", "hy4-flash", "s", "g", MockRepo({}, {}), harness.Source()))
        assert r["flags"]["empty_steps"] == 1 and r["flags"]["truncated_steps"] == 1

def test_api_failure_not_cached(monkeypatch, tmp_path):
    monkeypatch.setenv("FIREWORKS_API_KEY", "x"); monkeypatch.chdir(tmp_path)
    async def nosleep(*a, **k): return None
    monkeypatch.setattr(harness.asyncio, "sleep", nosleep)
    c = harness.LLMClient(Budget(10, "t"), transport=httpx.MockTransport(lambda req: httpx.Response(503)))
    r = asyncio.run(harness.run_agent(c, "r3", "hy4-flash", "s", "g", MockRepo({}, {}), harness.Source()))
    assert r.get("error") and not os.path.exists("runs/transcripts/r3.json")
