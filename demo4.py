import re
from typing import Dict


def parse_address(address: str) -> Dict[str, str]:
    """Convert a unstructured US-style address into a normalized dictionary."""
    normalized = re.sub(r"\s+", " ", address.strip())
    if not normalized:
        return {}

    parts = [part.strip() for part in normalized.split(",") if part.strip()]
    if not parts:
        return {}

    street = ""
    apt = ""
    city = ""
    state = ""
    zip_code = ""

    state_zip_match = re.match(r"^(?P<state>[A-Za-z]{2})\s*(?P<zip>\d{5}(?:-\d{4})?)$", parts[-1])
    if state_zip_match:
        state = state_zip_match.group("state").upper()
        zip_code = state_zip_match.group("zip")
        if len(parts) >= 3:
            city = parts[-2]
            if len(parts) >= 4 and re.match(r"^(apt|apartment|unit|suite|ste|building|bldg|floor|fl|room|rm)\s*([A-Za-z0-9-]+)$", parts[0], re.I):
                apt_match = re.match(r"^(apt|apartment|unit|suite|ste|building|bldg|floor|fl|room|rm)\s*([A-Za-z0-9-]+)$", parts[0], re.I)
                apt = apt_match.group(2)
                street = parts[1]
            else:
                street = parts[0]

    result: Dict[str, str] = {}
    if street:
        result["street"] = street
    if apt:
        result["apt"] = apt
    if city:
        result["city"] = city
    if state:
        result["state"] = state
    if zip_code:
        result["zip"] = zip_code
    return result


if __name__ == "__main__":
    examples = [
        "123 Main St, Springfield, IL 62701",
        "Apt 4B, 456 Elm Ave, New York, NY 10001",
    ]
    for example in examples:
        print(example)
        print(parse_address(example))
        print()
