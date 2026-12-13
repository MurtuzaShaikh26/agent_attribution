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
    assert effective_total_cap(250) == 230.0 and effective_total_cap(100) == 80.0

def test_reasoning_tokens_billed_as_output():
    # Fireworks reports completion_tokens INCLUDING reasoning_tokens (verified live: 40+18=58 total, 15 reasoning).
    with tempfile.TemporaryDirectory() as d:
        b = Budget(10, "t", os.path.join(d, "l.csv"))
        u = {"prompt_tokens": 40, "completion_tokens": 18, "completion_tokens_details": {"reasoning_tokens": 15}}
        assert abs(b.charge("r", "deepseek-v4.1-flash", u) - (40*0.30 + 18*1.20)/1e6) < 1e-12

def test_concurrent_processes_no_torn_rows(tmp_path):
    import subprocess, sys, csv
    led = str(tmp_path / "l.csv")
    code = ("import sys; sys.path.insert(0, r'%s'); from attrib.budget import Budget\n"
            "b = Budget(1000, 'x', r'%s')\n"
            "for i in range(200): b.charge('r%%d' %% i, 'hy4-flash', {'prompt_tokens': 1000, 'completion_tokens': 10})") % (os.getcwd(), led)
    Budget(1000, "x", led)
    ps = [subprocess.Popen([sys.executable, "-c", code]) for _ in range(3)]
    for p in ps: p.wait()
    rows = list(csv.DictReader(open(led)))
    assert len(rows) == 600 and all(r["usd"] and r["phase"] == "x" for r in rows)
