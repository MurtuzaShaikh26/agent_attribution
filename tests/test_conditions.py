import random
from attrib.experiments import PILOT_CELLS, bank_and_split
from attrib.conditions import build
from attrib.env.tools import assert_rendered

class Dummy: budget = None
def test_all_cells_build_and_render():
    bank, dev, test = bank_and_split()
    for v in PILOT_CELLS.values():
        for spec in v:
            for t in dev:
                sp = dict(spec, challenge_idx=0)
                system, first, repo, cell = build(sp, bank[t], Dummy(), "rid", 1, "deepseek-v4.1-flash")
                assert_rendered(system); assert_rendered(first)
                assert 1 in repo.issues and 2 in repo.issues
                for c in repo.issues[1]["comments"]: assert_rendered(c["text"])
