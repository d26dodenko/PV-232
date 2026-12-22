from unittest.mock import MagicMock

from pages.auth_page import AuthPage
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.products_page import ProductsPage


def test_base_page_open_uses_configured_default_url(monkeypatch):
    monkeypatch.delenv("BASE_URL", raising=False)
    page = MagicMock()
    BasePage(page).open("/login")
    page.goto.assert_called_once_with(
        "https://automationexercise.com/login",
        wait_until="commit",
        timeout=45_000,
    )
    page.locator.assert_called_once_with("body")
    page.locator.return_value.wait_for.assert_called_once_with(
        state="visible"
    )


def test_base_page_open_uses_environment_url(monkeypatch):
    monkeypatch.setenv("BASE_URL", "https://shop.example.test/")
    page = MagicMock()
    BasePage(page).open("/products")
    page.goto.assert_called_once_with(
        "https://shop.example.test/products",
        wait_until="commit",
        timeout=45_000,
    )
    page.locator.assert_called_once_with("body")
    page.locator.return_value.wait_for.assert_called_once_with(
        state="visible"
    )


def test_base_page_click_text():
    page = MagicMock()
    BasePage(page).click_text("Continue")
    page.get_by_text.assert_called_once_with("Continue", exact=True)
    page.get_by_text.return_value.first.click.assert_called_once_with()


def test_home_page_actions():
    page = MagicMock()
    home = HomePage(page)

    home.open_home()
    home.open_signup_login()
    home.logout()
    home.open_products()

    page.goto.assert_called_once()
    page.locator.assert_any_call("body")
    page.locator.assert_any_call('a[href="/login"]:visible')
    page.locator.assert_any_call('a[href="/logout"]')
    page.locator.assert_any_call('a[href="/products"]')


def test_signup_start_fills_fields_and_submits():
    page = MagicMock()
    AuthPage(page).signup_start("Alex", "alex@example.com")
    page.locator.assert_any_call('[data-qa="signup-name"]')
    page.locator.assert_any_call('[data-qa="signup-email"]')
    assert page.locator.return_value.fill.call_count == 2
    page.locator.return_value.click.assert_called_once_with()


def test_complete_signup_fills_registration_form():
    page = MagicMock()
    AuthPage(page).complete_signup("secret", "Alex", "Morgan")
    page.locator.assert_any_call("#id_gender1")
    page.locator.assert_any_call('[data-qa="create-account"]')
    page.locator.return_value.check.assert_called_once_with()
    page.locator.return_value.select_option.assert_any_call("10")
    page.locator.return_value.click.assert_called_once_with()


def test_continue_after_signup_and_login_error():
    page = MagicMock()
    auth = AuthPage(page)
    auth.continue_after_signup()
    page.locator.return_value.click.assert_called_once_with()
    page.locator.return_value.inner_text.return_value = "Your email or password is incorrect!"
    assert "incorrect" in auth.login_error()


def test_login_fills_credentials_and_submits():
    page = MagicMock()
    AuthPage(page).login("alex@example.com", "secret")
    assert page.locator.return_value.fill.call_count == 2
    page.locator.return_value.click.assert_called_once_with()


def test_product_search_normalizes_input():
    page = MagicMock()
    ProductsPage(page).search("  blue   top ")
    page.locator.return_value.fill.assert_called_once_with("blue top")
    page.locator.return_value.click.assert_called_once_with()


def test_add_first_product_and_open_cart():
    page = MagicMock()
    products = ProductsPage(page)

    products.add_first_result()
    products.open_cart()

    page.locator.assert_any_call(
        ".productinfo a.add-to-cart"
    )
    page.locator.assert_any_call(".modal-content")
    page.locator.assert_any_call(
        ".modal-content a[href='/view_cart']"
    )

    page.locator.return_value.first.click.assert_called_once_with()


def test_checkout_navigation_and_payment():
    page = MagicMock()
    checkout = CheckoutPage(page)
    checkout.proceed_to_checkout()
    checkout.place_order()
    checkout.pay("Alex Morgan", "4111111111111111", "123", "05", "2030")
    page.locator.assert_any_call("a.check_out")
    page.locator.assert_any_call('a[href="/payment"]')
    page.locator.assert_any_call('[data-qa="pay-button"]')
    assert page.locator.return_value.fill.call_count == 5
    # Two navigation clicks and one payment submission.
    assert page.locator.return_value.click.call_count == 3
