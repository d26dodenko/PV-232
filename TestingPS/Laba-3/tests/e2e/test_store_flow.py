import uuid

import pytest

from pages.auth_page import AuthPage
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from pages.test_data import make_test_email

TEST_SECRET = "Pv232_Test!2026"


@pytest.mark.external
def test_register_login_search_cart_checkout_logout(page):
    name = "Alex Student"
    email = make_test_email("alex.student", uuid.uuid4().hex[:10])
    home = HomePage(page)
    auth = AuthPage(page)
    products = ProductsPage(page)
    checkout = CheckoutPage(page)

    home.open_home()
    home.open_signup_login()
    auth.signup_start(name, email)
    auth.complete_signup(TEST_SECRET, "Alex", "Student")
    assert page.locator('h2[data-qa="account-created"]').is_visible()
    auth.continue_after_signup()
    assert page.get_by_text("Logged in as Alex Student").is_visible()

    home.logout()
    home.open_signup_login()
    auth.login(email, TEST_SECRET)
    assert page.get_by_text("Logged in as Alex Student").is_visible()

    home.open_products()
    products.search("Blue Top")
    assert page.get_by_text("Searched Products", exact=True).is_visible()
    assert page.locator(".productinfo").filter(has_text="Blue Top").count() > 0
    products.add_first_result()
    products.open_cart()
    assert page.locator("#cart_info_table tr").filter(
        has_text="Blue Top"
    ).count() > 0

    checkout.proceed_to_checkout()
    checkout.place_order()
    checkout.pay("Alex Student", "4111111111111111", "123", "05", "2030")
    assert page.locator('h2[data-qa="order-placed"]').is_visible()

    home.logout()
    assert page.locator('a[href="/login"]').is_visible()


@pytest.mark.external
def test_login_rejects_invalid_credentials(page):
    home = HomePage(page)
    auth = AuthPage(page)
    home.open_home()
    home.open_signup_login()
    auth.login("missing.user@example.com", "wrong-password")
    assert "incorrect" in auth.login_error().lower()
