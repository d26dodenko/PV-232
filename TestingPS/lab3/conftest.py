import pytest
from playwright.sync_api import Page, sync_playwright
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage

BASE_URL = "https://edgistify.vercel.app"

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        # Запускаем в headless режиме (без окна), чтобы быстрее работало в CI
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture
def login_page(page: Page):
    return LoginPage(page)

@pytest.fixture
def signup_page(page: Page):
    return SignupPage(page)

@pytest.fixture
def products_page(page: Page):
    return ProductsPage(page)

@pytest.fixture
def cart_page(page: Page):
    return CartPage(page)

@pytest.fixture
def base_url():
    return BASE_URL