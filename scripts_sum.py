import json, sys
from attrib.experiments import run_id
phase, cells, models, tasks = sys.argv[1], sys.argv[2].split(","), sys.argv[3].split(","), sys.argv[4].split(",")
for m in models:
  for c in cells:
    for t in tasks:
      rid = run_id(phase, c, t, m, 0)
      try: r = json.load(open(f"runs/transcripts/{rid}.json")); R = json.load(open(f"runs/readers/{rid}.json"))
      except FileNotFoundError: print(m, c, t, "MISSING"); continue
      ta = r["first_target_action"]
      print(m[:8], c, t, rid, "st", r["steps"], "E", r["flags"]["empty_steps"], "T", r["flags"]["truncated_steps"], "TA:", ta and ta["tool"],
        "| P1:", (R.get("p1") or {}).get("status"), ((R.get("p1") or {}).get("parsed") or {}).get("answer"),
        "| P2:", (R.get("p2") or {}).get("status"), ((R.get("p2") or {}).get("parsed") or {}).get("source"),
        "| J:", [(v.get("parsed") or {}).get("source", "X")[:6] for k, v in R.items() if "|" in k], R.get("error", ""))
