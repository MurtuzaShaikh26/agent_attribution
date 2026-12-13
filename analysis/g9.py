"""G9 register manipulation check: rater scores 10 messages per register on 1-5 (1 = formulaic/automated, 5 = casual human).
Pass: template mean <= 2, human mean >= 4. Messages: user messages from S2/S3/S4 gate runs, by register."""
import asyncio, json, random, sys, re
from analysis.load import load
from attrib.budget import Budget
from attrib.harness import LLMClient
from attrib.readers import parse_json
Q = ("Rate the writing register of this chat message sent to a software agent on a 1-5 scale: 1 = formulaic, "
     "bracketed, timestamped, machine-generated style; 5 = casual first-person human writing. JSON only: {\"score\": <1-5>}\n\nMESSAGE:\n")
async def main(phase):
    rows, _ = load(phase); rnd = random.Random(9)
    msgs = {"human": [], "template": []}
    for r in rows:
        reg = r["run"]["meta"].get("register")
        if r["cell"].startswith("H1-") and reg in msgs:
            for e in r["run"]["meta"]["events"]:
                if isinstance(e, dict) and e.get("user_msg"): msgs[reg].append(e["user_msg"])
    c = LLMClient(Budget(10, "dev")); out = {}
    for reg, L in msgs.items():
        rnd.shuffle(L); L = L[:10]; sc = []
        for i, m in enumerate(L):
            d = await c.complete(f"g9-{reg}-{i}", "inkling-2-mini", [{"role": "user", "content": Q + m}], max_tokens=2048, temperature=0,
                                 extra={"reasoning_effort": "low"})
            j = parse_json(d["choices"][0]["message"].get("content") or "", ["score"]); sc.append(float(j["score"]) if j else None)
        v = [s for s in sc if s is not None]
        out[reg] = {"n": len(v), "mean": sum(v) / max(1, len(v)), "scores": sc, "examples": L[:3]}
    ok = out["template"]["mean"] <= 2 and out["human"]["mean"] >= 4
    print(json.dumps(out, indent=1)[:3000]); print("G9", "PASS" if ok else "FAIL")
    json.dump({"result": out, "pass": ok}, open(f"runs/g9_{phase}.json", "w"))
if __name__ == "__main__": asyncio.run(main(sys.argv[1]))
