# tickets.py

def calculate_ticket_price(
    base_price: float,
    baggage_kg: float,
    is_student: bool,
    promo_code: str | None = None,
    is_international: bool = False,
) -> float:
    """
    Расчёт итоговой стоимости авиабилета с учётом багажа и скидок.

    Бизнес-правила:
    1. base_price < 0 -> ValueError("base_price must be >= 0")
    2. baggage_kg < 0 -> ValueError("baggage_kg must be >= 0")
    3. Доплата за багаж:
       - baggage_kg <= 20 -> 0 (норма)
       - 20 < baggage_kg <= 30 -> (baggage_kg - 20) * 200
       - baggage_kg > 30 -> 2000 + (baggage_kg - 30) * 500
         (сверхтяжёлый багаж — отдельный тариф)
    4. Студенческая скидка: -20% от base_price (не от багажа!)
    5. Промокод "FLY50" -> -50% от base_price (складывается со студенческой)
       Любой другой непустой промокод -> ValueError("unknown promo code")
       promo_code=None или "" -> без скидки
    6. Международный рейс: +15% к итоговой сумме (сборы), применяется ПОСЛЕ скидок
    7. Багаж к скидкам НЕ применяется (доплата за багаж всегда полная)
    8. Итог = (base_price после скидок) * (1.15 если international) + доплата за багаж
    9. Округление до 2 знаков через round()
    """
    if base_price < 0:
        raise ValueError("base_price must be >= 0")
    if baggage_kg < 0:
        raise ValueError("baggage_kg must be >= 0")

    # --- доплата за багаж ---
    if baggage_kg <= 20:
        baggage_fee = 0.0
    elif baggage_kg <= 30:
        baggage_fee = (baggage_kg - 20) * 200.0
    else:
        baggage_fee = 2000.0 + (baggage_kg - 30) * 500.0

    # --- скидки на базовую цену ---
    price = float(base_price)

    if is_student:
        price *= 0.80

    if promo_code:
        if promo_code == "FLY50":
            price *= 0.50
        else:
            raise ValueError("unknown promo code")

    # --- международный сбор ---
    if is_international:
        price *= 1.15

    total = price + baggage_fee
    return round(total, 2)