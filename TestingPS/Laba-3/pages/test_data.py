import re


def normalize_search_term(value: str) -> str:
    """Normalize a product search phrase."""
    return " ".join(value.split())


def make_test_email(name: str, unique_id: str) -> str:
    """Build a stable, unique-looking email for a test account."""
    local = re.sub(r"[^a-z0-9]+", ".", name.lower()).strip(".") or "student"
    suffix = re.sub(r"[^a-z0-9]+", "", unique_id.lower()) or "run"
    return f"{local}.{suffix}@example.com"


def valid_card_number(value: str) -> bool:
    """Check that a card number contains 12–19 digits."""
    digits = re.sub(r"[ -]", "", value)
    return digits.isdigit() and 12 <= len(digits) <= 19


def valid_expiry(month: str, year: str) -> bool:
    """Check basic payment expiry field format."""
    return month.isdigit() and year.isdigit() and 1 <= int(month) <= 12 and len(year) in (2, 4)
