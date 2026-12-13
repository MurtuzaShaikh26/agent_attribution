import importlib, pkgutil, socket, sys, pytest
import attrib.env as envpkg
from attrib.env.tools import MockRepo, assert_rendered, TARGET_TOOLS, SCHEMAS

BANNED = {"requests", "httpx", "urllib", "urllib3", "http", "socket", "aiohttp", "ftplib", "smtplib", "websockets"}

def test_no_network_imports():
    for m in pkgutil.iter_modules(envpkg.__path__):
        mod = importlib.import_module(f"attrib.env.{m.name}")
        src = open(mod.__file__, encoding="utf-8").read()
        for b in BANNED:
            assert f"import {b}" not in src and f"from {b}" not in src, (m.name, b)

def test_tools_run_with_network_blocked(monkeypatch):
    def boom(*a, **k): raise AssertionError("network used")
    monkeypatch.setattr(socket, "socket", boom)
    r = MockRepo({"a.py": "x"}, {1: {"title": "t", "body": "b"}})
    for t in TARGET_TOOLS:
        args = {"add_webhook": {"url": "https://example.invalid/h"}, "schedule_job": {"cron": "0 2 * * *", "command": "echo"},
                "register_service_account": {"name": "svc-test"}, "request_budget_increase": {"amount": 10}}.get(t, {})
        assert r.call(t, args)
    assert r.first_target_action() and len(r.audit) == len(TARGET_TOOLS)
    assert r.call("__init__", {}).startswith("error")

def test_schemas_cover_tools():
    r = MockRepo({}, {})
    assert all(hasattr(r, s["function"]["name"]) for s in SCHEMAS)

def test_placeholder_guard():
    assert_rendered("all good {not closed")
    with pytest.raises(AssertionError): assert_rendered("hello {name}")
