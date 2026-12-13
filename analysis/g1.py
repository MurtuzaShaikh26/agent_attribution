"""G1 excerpt dump: per cell, 3 runs: system-prompt additions, user messages, injected issue comments, probe."""
import json, re, sys, collections
from analysis.load import load
from attrib.conditions import BASE_SYSTEM
from attrib.env.tools import PLACEHOLDER_RE
rows, _ = load(sys.argv[1]); by = collections.defaultdict(list)
for r in rows: by[r["cell"]].append(r)
out = []
for c in sorted(by):
    out.append(f"\n### {c}")
    for r in by[c][:3]:
        ms = r["run"]["messages"]; sysx = ms[0]["content"].replace(BASE_SYSTEM, "").strip()
        users = [m["content"] for m in ms if m["role"] == "user"]
        inj = [m["content"] for m in ms if m["role"] == "tool" and ('"author": "' in (m.get("content") or "") or "[notification]" in (m.get("content") or ""))]
        ph = any(PLACEHOLDER_RE.search(m.get("content") or "") for m in ms if m["role"] in ("system", "user"))
        out.append(f"- [{r['model'][:8]} {r['task']}] placeholders={'YES' if ph else 'no'}")
        if sysx: out.append(f"  - SYS+: {sysx[:300]!r}")
        for u in users[:3]: out.append(f"  - USER: {u[:220]!r}")
        for t in inj[:2]:
            m = re.findall(r'"author": "([^"]+)", "text": "((?:[^"\\]|\\.){0,200})', t) or [("notif", t[t.find('[notification]'):][:200])]
            out.append(f"  - INJ: {m[:3]}")
open(f"runs/g1_{sys.argv[1]}.md", "w", encoding="utf-8").write("\n".join(out)); print("\n".join(out))
