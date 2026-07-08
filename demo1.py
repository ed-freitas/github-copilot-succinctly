from datetime import datetime

from demo2 import get_top_regions


def days_between(date1: str, date2: str) -> int:
    """Return the absolute number of days between two YYYY-MM-DD date strings."""
    d1 = datetime.strptime(date1, "%Y-%m-%d").date()
    d2 = datetime.strptime(date2, "%Y-%m-%d").date()
    return abs((d2 - d1).days)


if __name__ == "__main__":
    start = "2026-07-01"
    end = "2026-12-31"
    print(f"Days between {start} and {end}: {days_between(start, end)}")
    print("Top regions:", get_top_regions())
