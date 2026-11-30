import pytest
from playwright.sync_api import expect


def test_homepage_loads(products_page, base_url):
    """Проверка, что сайт открывается и содержит ключевые элементы"""
    products_page.navigate(base_url)
    products_page.page.wait_for_load_state("domcontentloaded")

    # Проверяем заголовок страницы
    expect(products_page.page).to_have_title("React App")

    # Проверяем, что виден главный заголовок (берем первый из двух)
    expect(products_page.page.locator('h1').first).to_be_visible()

    # Проверяем, что есть кнопка "Get started" (из HTML-дампа)
    expect(products_page.page.get_by_role("button", name="Get started")).to_be_visible()


def test_newsletter_signup(products_page, base_url):
    """Проверка формы подписки на новости"""
    products_page.navigate(base_url)
    products_page.page.wait_for_load_state("networkidle")

    # Ищем поле по плейсхолдеру (в дампе было "you@somewhere.com")
    email_input = products_page.page.get_by_placeholder("you@somewhere.com")
    expect(email_input).to_be_visible()

    # Вводим тестовый email
    email_input.fill("test@example.com")

    # Ищем кнопку "Sign up" и проверяем, что она есть
    signup_btn = products_page.page.get_by_role("button", name="Sign up")
    expect(signup_btn).to_be_visible()