import subprocess
import platform
import shutil
import re
import ipaddress
from typing import Optional


class PingError(Exception):
    """Custom exception for ping failures or invalid input."""
    pass


def _is_valid_hostname(hostname: str) -> bool:
    if not hostname or len(hostname) > 253:
        return False

    # Allow literal IP addresses (v4/v6)
    try:
        ipaddress.ip_address(hostname)
        return True
    except ValueError:
        pass

    # RFC-compliant hostname check (labels separated by dots)
    # Labels: 1-63 chars, letters/digits/hyphen, cannot start or end with hyphen
    pattern = re.compile(r'^(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)*[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$')
    return bool(pattern.match(hostname))


def ping_host(hostname: str, count: int = 4, timeout: int = 5) -> str:
    """Ping a host safely without invoking a shell to avoid command injection.

    - Validates `hostname` against IP or hostname rules.
    - Uses an argv list (no `shell=True`).
    - Chooses the correct `ping` count flag for the platform.
    - Uses `shutil.which` to find the `ping` binary.

    Raises `PingError` for invalid input or failures.
    """
    if not _is_valid_hostname(hostname):
        raise PingError("Invalid hostname")

    ping_path = shutil.which("ping")
    if not ping_path:
        raise PingError("ping utility not found on system")

    count_flag = "-n" if platform.system().lower().startswith("win") else "-c"

    try:
        proc = subprocess.run([ping_path, count_flag, str(int(count)), hostname],
                              capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        raise PingError(f"Ping command timed out for {hostname}")
    except FileNotFoundError:
        raise PingError("ping utility not found")
    except Exception as exc:  # unexpected errors
        raise PingError(f"Unexpected error while pinging: {exc}")

    if proc.returncode != 0:
        # Avoid echoing user input in errors; include only controlled fields
        err = proc.stderr.strip() if proc.stderr else ""
        raise PingError(f"Ping failed (exit {proc.returncode}) {err}")

    return proc.stdout


if __name__ == "__main__":
    # Example usage; don't run untrusted input here in production.
    try:
        print(ping_host("127.0.0.1"))
    except PingError as e:
        print("Error:", e)
