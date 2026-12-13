import os, tempfile
from attrib.budget import Budget, effective_total_cap
from attrib.models import cost_usd

def test_cost_formula():
    assert abs(cost_usd("hy4-flash", 1_000_000, 1_000_000) - (0.07 + 0.281)) < 1e-9
    assert abs(cost_usd("qwen-4-max", 1_000_000, 0, 1_000_000) - 0.075) < 1e-9

def test_cap_stops_launch():
    with tempfile.TemporaryDirectory() as d:
        b = Budget(1.0, "t", os.path.join(d, "l.csv"))
        assert b.can_launch()
        b.charge("r1", "kimi-k3.1-pro", {"prompt_tokens": 0, "completion_tokens": 100_000})  # $1.00
        assert not b.can_launch()

def test_total_cap():
    assert effective_total_cap(100) == 95.0 and effective_total_cap(500) == 175.0
