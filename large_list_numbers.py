from typing import Iterable, List


def process(data: Iterable[int]) -> List[int]:
    """Return each positive number from ``data`` doubled."""
    return [value * 2 for value in data if value > 0]