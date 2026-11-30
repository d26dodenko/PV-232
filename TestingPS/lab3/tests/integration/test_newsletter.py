
from playwright.sync_api import expect


def test_newsletter_form_integration(page, base_url):
    """
    Проверяем взаимодействие браузера,
    страницы и формы подписки.
    """

    # Открываем интернет-магазин
    page.goto(base_url)

    # Находим поле электронной почты
    email_input = page.get_by_placeholder("you@somewhere.com")

    # Проверяем, что поле отображается
    expect(email_input).to_be_visible()

    # Вводим тестовую почту
    email_input.fill("integration-test@example.com")

    # Проверяем, что введённый текст сохранился
    expect(email_input).to_have_value(
        "integration-test@example.com"
    )

    # Находим кнопку подписки
    signup_button = page.get_by_role(
        "button",
        name="Sign up"
    )

    # Проверяем, что кнопка отображается
    expect(signup_button).to_be_visible()

    # Проверяем, что кнопка активна
    expect(signup_button).to_be_enabled()
