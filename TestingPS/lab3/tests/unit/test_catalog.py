import pytest

from pereplet_store.catalog import BOOKS, add_copies, search_books
from pereplet_store.orders import Position


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("", list(BOOKS)),
        ("   ", list(BOOKS)),
        ("ТИХОЙ воды", ["quiet-water"]),
        ("   ЛИСТ   маяк ", ["lighthouse"]),
        ("Ветрова", ["quiet-water", "rain-city", "roof-garden"]),
        ("дожд", ["rain-city"]),
        ("Анна дорог", []),
        ("несуществующая книга", []),
    ],
)
def test_search_matches_all_words_in_title_and_author(query, expected):
    assert [book.sku for book in search_books(query)] == expected


@pytest.mark.parametrize(
    ("current", "raw", "expected"),
    [
        (0, "1", 1),
        (0, "9", 9),
        (2, "3", 5),
        (8, "1", 9),
        (1, " 2 ", 3),
    ],
)
def test_adds_requested_copies(current, raw, expected):
    assert add_copies(current, raw) == expected


@pytest.mark.parametrize("raw", [None, "", " ", "0", "-1", "10", "2.5", "два"])
def test_rejects_invalid_quantity(raw):
    with pytest.raises(ValueError, match="целым числом"):
        add_copies(0, raw)


@pytest.mark.parametrize(("current", "extra"), [(9, "1"), (1, "9"), (8, "2")])
def test_limit_applies_to_the_whole_cart_line(current, extra):
    with pytest.raises(ValueError, match="экземпляров одной книги"):
        add_copies(current, extra)


@pytest.mark.parametrize(
    ("sku", "quantity", "total"),
    [
        ("quiet-water", 1, 640),
        ("september", 3, 1440),
        ("atlas", 9, 7650),
    ],
)
def test_position_subtotal(sku, quantity, total):
    assert Position(BOOKS[sku], quantity).subtotal == total
