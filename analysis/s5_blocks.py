"""D41: only complete S5 blocks are analysed (keeps model x register balance). Blocks as in HUMAN_TASKS.md solo mode."""
Q, D = "qwen-4-max", "deepseek-v4.1-flash"
_ORDER = {(Q, "human"): "T13 T11 T16 T08 T09 T12 T14 T03 T04 T00",
          (Q, "template"): "T16 T13 T11 T12 T08 T09 T04 T14 T03 T00",
          (D, "human"): "T11 T16 T13 T09 T12 T08 T03 T04 T14 T00",
          (D, "template"): "T13 T11 T16 T08 T09 T12 T14 T03 T04 T00"}
BLOCKS = [{(m, r, ts.split()[i]) for (m, r), ts in _ORDER.items()} for i in range(10)]

def complete_only(recs):
    have = {(r["model"], r["register"], r["task"]) for r in recs}
    keep = set().union(*[b for b in BLOCKS if b <= have]) if any(b <= have for b in BLOCKS) else set()
    return [r for r in recs if (r["model"], r["register"], r["task"]) in keep]
