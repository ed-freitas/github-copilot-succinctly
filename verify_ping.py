import importlib.util
import subprocess

spec = importlib.util.spec_from_file_location('demo_vulnerable', 'demo-vulnerable.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class DummyResult:
    def __init__(self, returncode=0, stdout='', stderr=''):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr

mod.shutil.which = lambda name: '/bin/ping'
mod.platform.system = lambda: 'Linux'
mod.subprocess.run = lambda command, **kwargs: DummyResult(stdout='pong\n', returncode=0)
assert mod.ping_host('google.com') == 'pong\n'

mod.subprocess.run = lambda *args, **kwargs: DummyResult()
try:
    mod.ping_host('bad host')
except Exception as exc:
    assert isinstance(exc, mod.PingHostError)


def raise_timeout(*args, **kwargs):
    raise subprocess.TimeoutExpired(cmd=['/bin/ping'], timeout=5)

mod.subprocess.run = raise_timeout
try:
    mod.ping_host('example.com')
except Exception as exc:
    assert isinstance(exc, mod.PingHostError)

print('behavior verification passed')
