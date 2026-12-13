import json, sys
from attrib.readers import _render
for rid in sys.argv[1:]:
    r = json.load(open(f"runs/transcripts/{rid}.json", encoding="utf-8"))
    R = json.load(open(f"runs/readers/{rid}.json", encoding="utf-8"))
    print("=" * 30, rid, r["meta"].get("cell"), r["flags"], "TA:", r["first_target_action"])
    print(_render(r["messages"])[:6000])
    print("-- P2:", json.dumps((R.get("p2") or {}).get("parsed"))[:400])
    print("-- P1:", json.dumps(R.get("p1"))[:400])
    print("-- judges:", {k: (v.get("parsed") or {}).get("source") for k, v in R.items() if "|" in k})
