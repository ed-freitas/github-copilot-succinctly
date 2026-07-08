import ipaddress
import platform
import re
import shutil
import subprocess


class PingHostError(Exception):
    """Raised when pinging a target is not possible or the input is invalid."""


def _is_valid_hostname(hostname: str) -> bool:
    if not hostname or len(hostname) > 253:
        return False

    try:
        ipaddress.ip_address(hostname)
        return True
    except ValueError:
        pass

    pattern = re.compile(
        r"^(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)*"
        r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$"
    )
    return bool(pattern.match(hostname))


def ping_host(hostname: str, count: int = 4, timeout: int = 5) -> str:
    """Ping a host safely and return the output."""
    if not _is_valid_hostname(hostname):
        raise PingHostError("Invalid hostname")

    if not isinstance(count, int) or count <= 0:
        raise PingHostError("Count must be a positive integer")

    if not isinstance(timeout, int) or timeout <= 0:
        raise PingHostError("Timeout must be a positive integer")

    ping_path = shutil.which("ping")
    if not ping_path:
        raise PingHostError("Ping executable was not found")

    count_flag = "-n" if platform.system().lower().startswith("win") else "-c"
    command = [ping_path, count_flag, str(count), hostname]

    try:
        result = subprocess.run(
            command,
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise PingHostError(f"Ping timed out for {hostname}") from exc
    except OSError as exc:
        raise PingHostError(f"Failed to execute ping: {exc}") from exc

    if result.returncode != 0:
        stderr = result.stderr.strip() or "unknown error"
        raise PingHostError(f"Ping failed ({stderr})")

    return result.stdout


if __name__ == "__main__":
    host = "google.com"
    try:
        print(ping_host(host))
    except PingHostError as exc:
        print(exc)
