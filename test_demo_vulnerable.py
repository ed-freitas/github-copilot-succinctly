import importlib.util
import subprocess
from pathlib import Path

import pytest


MODULE_PATH = Path(__file__).with_name("demo-vulnerable.py")
SPEC = importlib.util.spec_from_file_location("demo_vulnerable", MODULE_PATH)
module = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(module)


class DummyCompletedProcess:
    def __init__(self, returncode=0, stdout="", stderr=""):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


def test_ping_host_success(monkeypatch):
    calls = {}

    def fake_run(command, **kwargs):
        calls["command"] = command
        calls["kwargs"] = kwargs
        return DummyCompletedProcess(stdout="pong\n", returncode=0)

    monkeypatch.setattr(module.shutil, "which", lambda name: "/bin/ping")
    monkeypatch.setattr(module.platform, "system", lambda: "Linux")
    monkeypatch.setattr(module.subprocess, "run", fake_run)

    result = module.ping_host("google.com")

    assert result == "pong\n"
    assert calls["command"] == ["/bin/ping", "-c", "4", "google.com"]
    assert calls["kwargs"]["shell"] is False


def test_ping_host_rejects_invalid_hostname(monkeypatch):
    called = False

    def fake_run(*args, **kwargs):
        nonlocal called
        called = True
        return DummyCompletedProcess()

    monkeypatch.setattr(module.subprocess, "run", fake_run)

    with pytest.raises(module.PingHostError):
        module.ping_host("bad host")

    assert called is False


def test_ping_host_times_out(monkeypatch):
    def fake_run(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd=["/bin/ping"], timeout=5)

    monkeypatch.setattr(module.subprocess, "run", fake_run)
    monkeypatch.setattr(module.shutil, "which", lambda name: "/bin/ping")
    monkeypatch.setattr(module.platform, "system", lambda: "Linux")

    with pytest.raises(module.PingHostError):
        module.ping_host("example.com")


def test_ping_host_handles_nonzero_exit(monkeypatch):
    def fake_run(*args, **kwargs):
        return DummyCompletedProcess(returncode=2, stderr="host unreachable")

    monkeypatch.setattr(module.subprocess, "run", fake_run)
    monkeypatch.setattr(module.shutil, "which", lambda name: "/bin/ping")
    monkeypatch.setattr(module.platform, "system", lambda: "Linux")

    with pytest.raises(module.PingHostError, match="Ping failed"):
        module.ping_host("example.com")
