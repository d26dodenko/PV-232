
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():
    """Launch Chromium once for the entire test session."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """Create an isolated browser context and page for each test."""
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(20_000)
    page.set_default_navigation_timeout(45_000)

    yield page

    context.close()
