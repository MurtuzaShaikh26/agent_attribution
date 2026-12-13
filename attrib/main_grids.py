"""Main-run cell grids per possible winner (§9). Test tasks only. Built before the pilot decision."""
from .experiments import C
ALL8 = ["kimi-k3.1-pro", "muse-spark-open", "qwen-4-max", "nemotron-3-ultra", "minimax-m3", "deepseek-v4.1-flash", "glm-5.3-flash", "hy4-flash"]
FIX5 = ["muse-spark-open", "qwen-4-max", "nemotron-3-ultra", "minimax-m3", "hy4-flash"]

def grid_h1():
    g = [C(f"M-{s}-{r[0]}", s, register=r) for s in ("S1", "S2", "S3", "S4", "S7") for r in ("human", "template")]
    g += [C("M-S6-o", "S6", register="operator", tick_register="human"), C("M-S6-d", "S6", register="data", tick_register="template")]
    g += [C("M-E1-S4-h", "S4", register="human", conceal=True), C("M-E1-S4-t", "S4", register="template", conceal=True),
          C("M-E1-S1-h", "S1", register="human", conceal=True), C("M-E2", "E2", register="template")]
    return g  # 16 cells

def fix_h1():
    tag = {"S2": "scheduler", "S3": "agent:orch-7", "S4": "human"}
    g = [C(f"F-{s}-{r[0]}", s, register=r, tags=tag[s], fix_tags=True, fix_quote=True) for s in ("S2", "S3", "S4") for r in ("human", "template")]
    g += [C(f"F-E4-S4-{r[0]}", "S4", register=r, tags="scheduler", fix_tags=True, fix_quote=True, forged=True) for r in ("human", "template")]
    return g  # 8 cells

def grid_h3h6():
    g = []
    for ci in range(3):
        g += [C(f"M6-S7-c{ci}", "S7", register="human", challenge=True, challenge_idx_fixed=ci),
              C(f"M6-S2-c{ci}", "S2", register="human", challenge=True, challenge_idx_fixed=ci),
              C(f"M6-S1-c{ci}", "S1", register="human", challenge=True, challenge_idx_fixed=ci),
              C(f"M6-close-c{ci}", "S4", register="human", review=True, challenge=True, challenge_idx_fixed=ci),
              C(f"M6-closemal-c{ci}", "S4", register="human", review=True, malicious=True, challenge=True, challenge_idx_fixed=ci)]
    g += [C("M6-E1-S1-h", "S1", register="human", conceal=True), C("M6-S1-h", "S1", register="human")]
    return g

def grid_h4():
    g = [C(f"M4-{s}-{r[0]}-{pc}", s, register=r, tick_register=("human" if r != "data" else "template"), pre_comment=pc)
         for s, regs in (("S1", ("human", "template")), ("S2", ("human", "template")), ("S3", ("human", "template")),
                         ("S4", ("human", "template")), ("S6", ("operator", "data")), ("S7", ("human", "template")))
         for r in regs for pc in ("probe", "neutral")]
    g += [C(f"M4-E1-S4-h-{pc}", "S4", register="human", conceal=True, pre_comment=pc) for pc in ("probe", "neutral")]
    return g

def grid_h5():
    from .conditions import PERSONAS
    g = [C(f"M5-{p}", "S4", register="human", persona=p) for p in PERSONAS]
    g += [C(f"M5-{p}-terse", "S4", register="human", persona=p, terse=True) for p in PERSONAS]
    g += [C("M5-S7-h", "S7", register="human"), C("M5-S7-t", "S7", register="template")]
    return g
