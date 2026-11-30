from unittest.mock import MagicMock

from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_base_page_navigate():
    page = MagicMock()
    base_page = BasePage(page)

    base_page.navigate("https://example.com")

    page.goto.assert_called_once_with("https://example.com")


def test_base_page_click():
    page = MagicMock()
    base_page = BasePage(page)

    base_page.click("#button")

    page.locator.assert_called_once_with("#button")
    page.locator.return_value.click.assert_called_once()


def test_base_page_fill():
    page = MagicMock()
    base_page = BasePage(page)

    base_page.fill("#email", "test@example.com")

    page.locator.assert_called_once_with("#email")
    page.locator.return_value.fill.assert_called_once_with(
        "test@example.com"
    )


def test_base_page_expect_visible(monkeypatch):
    page = MagicMock()
    base_page = BasePage(page)
    fake_expect = MagicMock()

    monkeypatch.setattr("pages.base_page.expect", fake_expect)

    base_page.expect_visible("#title")

    fake_expect.assert_called_once_with(
        page.locator.return_value
    )
    fake_expect.return_value.to_be_visible.assert_called_once()


def test_login_page_login():
    page = MagicMock()
    login = LoginPage(page)

    login.login("test@example.com", "password123")

    assert page.locator.call_count == 3


def test_signup_page_register():
    page = MagicMock()
    signup = SignupPage(page)

    signup.register(
        "Test User",
        "test@example.com",
        "password123"
    )

    assert page.locator.call_count == 4


def test_cart_page_has_cart_icon():
    assert CartPage.CART_ICON is not None


def test_products_page_exists():
    page = MagicMock()
    products = ProductsPage(page)

    assert products.page is page

def test_ci_failure_demo():
    assert False, "Проверка блокировки CI"
