import pytest

from backend.domain import Shop


@pytest.fixture
def account():
    shop = Shop()
    uid = shop.register("Renat", "renat@example.test", "StudyPass123")
    return shop, uid


def test_register_login_and_authorize(account):
    shop, uid = account
    token, logged_uid = shop.login("RENAT@example.test", "StudyPass123")
    assert logged_uid == uid == shop.authorize(token)
    assert shop.users["renat@example.test"]["password_hash"] != "StudyPass123"


@pytest.mark.parametrize("name,email,password", [
    ("", "a@b.test", "12345678"), (None, "a@b.test", "12345678"),
    ("R", "invalid", "12345678"), ("R", None, "12345678"),
    ("R", "a@b.test", "short"), ("R", "a@b.test", None),
])
def test_invalid_registration(name, email, password):
    with pytest.raises(ValueError):
        Shop().register(name, email, password)


def test_duplicate(account):
    shop, _ = account
    with pytest.raises(ValueError, match="already exists"):
        shop.register("R", "RENAT@example.test", "StudyPass123")


@pytest.mark.parametrize("email,password", [("no@example.test", "StudyPass123"),
    ("renat@example.test", "wrong"), ("renat@example.test", None)])
def test_invalid_login(account, email, password):
    with pytest.raises(PermissionError):
        account[0].login(email, password)


def test_invalid_token(account):
    with pytest.raises(PermissionError):
        account[0].authorize("invalid")


@pytest.mark.parametrize("quantity", [1, 99])
def test_cart_boundaries(account, quantity):
    shop, uid = account
    item = shop.add(uid, "1", quantity, "M")
    assert item["price"] == 40
    assert shop.carts[uid][0]["quantity"] == quantity
    shop.remove(uid, item["_id"])
    assert shop.carts[uid] == []


@pytest.mark.parametrize("quantity", [0, -1, 100, 1.5, True])
def test_invalid_quantity(account, quantity):
    with pytest.raises(ValueError):
        account[0].add(account[1], "1", quantity, "S")


def test_missing_product(account):
    with pytest.raises(LookupError):
        account[0].add(account[1], "404", 1, "S")


def test_invalid_size(account):
    with pytest.raises(ValueError):
        account[0].add(account[1], "1", 1, "XXXL")


def test_remove_missing(account):
    with pytest.raises(LookupError):
        account[0].remove(account[1], "404")


@pytest.mark.parametrize("address", ["", "123", None])
def test_invalid_address(account, address):
    with pytest.raises(ValueError):
        account[0].checkout(account[1], address)


def test_empty_checkout(account):
    with pytest.raises(ValueError, match="empty"):
        account[0].checkout(account[1], "Moscow 1")


def test_checkout_total_and_isolation(account):
    shop, uid = account
    other = shop.register("Other", "other@example.test", "StudyPass123")
    shop.add(uid, "1", 2, "S")
    shop.add(uid, "2", 1, "M")
    order = shop.checkout(uid, "Moscow 1")
    assert order["totalPrice"] == 140
    assert len(order["products"]) == 2
    assert shop.carts[uid] == []
    assert shop.orders[uid] == [order]
    assert shop.orders[other] == []
