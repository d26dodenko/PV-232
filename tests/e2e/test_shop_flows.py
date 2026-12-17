import pytest
from playwright.sync_api import Page, expect
from pages.auth_page import AuthPage
from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage

TEST_USER = {
    "name": "Test User",
    "email": "testuser@example.com",
    "password": "StrongPassword123!"
}

def test_user_registration(page: Page):
    auth = AuthPage(page)
    auth.register(TEST_USER["name"], TEST_USER["email"], TEST_USER["password"])
    expect(auth.user_profile).to_be_visible()

def test_user_login(page: Page):
    auth = AuthPage(page)
    auth.login(TEST_USER["email"], TEST_USER["password"])
    expect(auth.user_profile).to_be_visible()

def test_search_product(page: Page):
    catalog = CatalogPage(page)
    catalog.search_product("Laptop")
    expect(catalog.product_cards.first).to_be_visible()

def test_add_to_cart(page: Page):
    catalog = CatalogPage(page)
    catalog.search_product("Laptop")
    catalog.add_first_product_to_cart()
    cart = CartPage(page)
    cart.open_cart()
    expect(cart.cart_items).to_have_count(1)

def test_checkout_order(page: Page):
    auth = AuthPage(page)
    auth.login(TEST_USER["email"], TEST_USER["password"])
    catalog = CatalogPage(page)
    catalog.search_product("Laptop")
    catalog.add_first_product_to_cart()
    cart = CartPage(page)
    cart.open_cart()
    cart.place_order()
    expect(cart.order_success_msg).to_be_visible()

def test_user_logout(page: Page):
    auth = AuthPage(page)
    auth.login(TEST_USER["email"], TEST_USER["password"])
    auth.logout()
    expect(auth.login_btn if hasattr(auth, "login_btn") else page.locator("a[href='/login']")).to_be_visible()
