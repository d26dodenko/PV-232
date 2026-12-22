from pages.test_data import (
    make_test_email,
    normalize_search_term,
    valid_card_number,
    valid_expiry,
)


def test_normalize_search_term():
    assert normalize_search_term("  blue   top  ") == "blue top"
    assert normalize_search_term("   ") == ""


def test_make_test_email():
    assert make_test_email("Alex Morgan", "Run-01") == "alex.morgan.run01@example.com"
    assert make_test_email("!!!", "") == "student.run@example.com"


def test_valid_card_number():
    assert valid_card_number("4111 1111 1111 1111") is True
    assert valid_card_number("4111abcd") is False
    assert valid_card_number("123") is False


def test_valid_expiry():
    assert valid_expiry("05", "2030") is True
    assert valid_expiry("13", "2030") is False
    assert valid_expiry("5", "2") is False
