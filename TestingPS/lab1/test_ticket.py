import pytest
from tickets import calculate_ticket_price


# ---------- позитивные / граничные ----------

def test_basic_ticket():
    """TC-01: без багажа, без скидок — цена как есть."""
    assert calculate_ticket_price(10000, 0, False) == 10000.0


def test_baggage_included_20():
    """TC-02: ровно 20 кг — багаж бесплатен."""
    assert calculate_ticket_price(10000, 20, False) == 10000.0


def test_baggage_just_above_20():
    """TC-03: 20.0001 кг — начинается доплата."""
    assert calculate_ticket_price(10000, 20.0001, False) == pytest.approx(10000.02)


def test_baggage_middle():
    """TC-04: 25 кг — доплата 5*200 = 1000."""
    assert calculate_ticket_price(10000, 25, False) == 11000.0


def test_baggage_boundary_30():
    """TC-05: ровно 30 кг — доплата 10*200 = 2000."""
    assert calculate_ticket_price(10000, 30, False) == 12000.0


def test_baggage_over_30_jump():
    """TC-06: 30.0001 кг — уже сверхтяжёлый тариф (скачок!)."""
    assert calculate_ticket_price(10000, 30.0001, False) == pytest.approx(12000.05)


def test_heavy_baggage():
    """TC-07: 35 кг — 2000 + 5*500 = 4500."""
    assert calculate_ticket_price(10000, 35, False) == 14500.0


def test_student_discount():
    """TC-08: студент — 20% скидка на базовую цену."""
    assert calculate_ticket_price(10000, 0, True) == 8000.0


def test_promo_discount():
    """TC-09: FLY50 — 50% скидка на базовую цену."""
    assert calculate_ticket_price(10000, 0, False, "FLY50") == 5000.0


def test_student_and_promo_stacked():
    """TC-10: студент + FLY50 — скидки перемножаются (0.8*0.5=0.4)."""
    assert calculate_ticket_price(10000, 0, True, "FLY50") == 4000.0


def test_international_fee():
    """TC-11: международный рейс — +15%."""
    assert calculate_ticket_price(10000, 0, False, is_international=True) == 11500.0


def test_everything_combined():
    """TC-12: студент + FLY50 + международный — 4000*1.15 = 4600."""
    assert calculate_ticket_price(10000, 0, True, "FLY50", True) == 4600.0


def test_baggage_not_discounted():
    """TC-13: багаж НЕ участвует в скидках: 8000 + 1000 = 9000."""
    assert calculate_ticket_price(10000, 25, True) == 9000.0


# ---------- негативные ----------

def test_negative_base_price():
    """TC-14: отрицательная базовая цена — ValueError."""
    with pytest.raises(ValueError, match="base_price must be >= 0"):
        calculate_ticket_price(-1, 0, False)


def test_negative_baggage():
    """TC-15: отрицательный вес багажа — ValueError."""
    with pytest.raises(ValueError, match="baggage_kg must be >= 0"):
        calculate_ticket_price(10000, -1, False)


def test_unknown_promo():
    """TC-16: неизвестный промокод — ValueError."""
    with pytest.raises(ValueError, match="unknown promo code"):
        calculate_ticket_price(10000, 0, False, "SALE")