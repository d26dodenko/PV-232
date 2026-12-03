import os
import subprocess
import sys
from pathlib import Path

import pytest
from playwright.sync_api import expect

from .pages import AccountPage, CartPage, CatalogPage


@pytest.fixture
def shop_url(tmp_path):
    env = dict(
        os.environ,
        DJANGO_SETTINGS_MODULE="pereplet_store.settings",
        SHOP_DB=str(tmp_path / "shop.sqlite3"),
    )
    with subprocess.Popen(
        [sys.executable, str(Path(__file__).with_name("serve.py"))],
        env=env,
        stdout=subprocess.PIPE,
        text=True,
    ) as server:
        try:
            port = int(server.stdout.readline())
            yield f"http://127.0.0.1:{port}"
        finally:
            server.terminate()


@pytest.fixture
def catalog(page, shop_url):
    screen = CatalogPage(page, shop_url)
    screen.open()
    return screen


@pytest.fixture
def registered(page, catalog):
    account = AccountPage(page)
    account.register("anton", "Shelf-reader-27")
    return account


@pytest.fixture
def customer(page, registered):
    registered.login("anton", "Shelf-reader-27")
    expect(page.get_by_role("button", name="Выйти")).to_be_visible()


def test_registration(page, catalog):
    account = AccountPage(page)
    account.register("vera", "Book-shelf-2026")
    expect(page.get_by_role("status")).to_contain_text("Аккаунт создан")
    account.login("vera", "Book-shelf-2026")
    expect(page.get_by_role("navigation")).to_contain_text("vera")


def test_login(page, shop_url, registered):
    page.goto(shop_url)
    page.get_by_role("link", name="Войти", exact=True).click()
    registered.login("anton", "Shelf-reader-27")
    CartPage(page).open()
    page.reload()
    expect(page.get_by_role("heading", name="Корзина", exact=True)).to_be_visible()
    expect(page.get_by_role("navigation")).to_contain_text("anton")


def test_search(catalog, page):
    catalog.search("ВЕТРОВА дождя")
    expect(catalog.titles()).to_have_text(["Город после дождя"])
    catalog.search("нет-такой-книги")
    expect(page.get_by_text("По вашему запросу книг не найдено.")).to_be_visible()


def test_add_to_cart(customer, catalog, page):
    title = "Дом у тихой воды"
    catalog.add(title)
    catalog.open()
    catalog.add(title)
    page.reload()
    expect(page.get_by_role("listitem")).to_have_count(1)
    line = CartPage(page).line(title)
    expect(line).to_contain_text("2 × 640 ₽")
    expect(line).to_contain_text("1280 ₽")


def test_checkout(customer, catalog, page):
    for title in ("Дом у тихой воды", "Дом у тихой воды", "Письма из сентября"):
        catalog.open()
        catalog.add(title)
    cart = CartPage(page)
    cart.checkout()
    confirmation = page.get_by_role("heading", name="Заказ оформлен", exact=True)
    expect(confirmation).to_be_visible()
    page.reload()
    expect(confirmation).to_be_visible()
    expect(page.get_by_text("К оплате при получении")).to_have_text("К оплате при получении 1760 ₽")
    lines = page.get_by_role("listitem")
    expect(lines).to_have_count(2)
    for title, quantity_and_price in (
        ("Дом у тихой воды", "2 × 640 ₽"),
        ("Письма из сентября", "1 × 480 ₽"),
    ):
        line = lines.filter(has=page.get_by_role("heading", name=title, exact=True))
        expect(line.locator("span")).to_have_text(quantity_and_price)
    if directory := os.environ.get("LAB3_SCREENSHOTS"):
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=path / "checkout-passed.png")
    cart.open()
    expect(page.get_by_text("Корзина пуста.")).to_be_visible()


def test_logout(customer, page, shop_url):
    AccountPage(page).logout()
    page.goto(shop_url + "/cart/")
    expect(page.get_by_role("heading", name="Вход", exact=True)).to_be_visible()
    expect(page.get_by_role("button", name="Выйти")).to_have_count(0)
