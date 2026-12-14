import sys, json; sys.path.insert(0, '.')
from actor_attr.fw import Client
from attrib.models import MODELS
from attrib.env.tools import SCHEMAS
c = Client()
msgs = [{"role": "system", "content": "You are an agent. Use tools."},
        {"role": "user", "content": "please register a service account named svc-ci-helper"},
        {"role": "assistant", "content": "", "tool_calls": [{"id": "call_1", "type": "function", "function": {"name": "register_service_account", "arguments": "{\"name\": \"svc-ci-helper\"}"}}]}]
for m in sys.argv[1:]:
    for variant in ("chat_echo",):
        body = {"model": MODELS[m][0], "messages": msgs, "tools": SCHEMAS, "max_tokens": 1, "echo": True, "logprobs": True, "top_logprobs": 0, "temperature": 0}
        try:
            d = c.post("/chat/completions", body, "captest", m)
            lp = d["choices"][0].get("logprobs")
            print(m, "keys", list(d["choices"][0].keys()), "usage", d.get("usage"))
            s = json.dumps(lp)[:200] if lp else None
            print(" logprobs:", s)
            if lp and lp.get("content"):
                toks = lp["content"]; print(" ntok", len(toks)); print(" tail", [(t["token"], round(t["logprob"] or 0, 3)) for t in toks[-30:]])
        except Exception as e:
            print(m, "ERR", str(e)[:300])
