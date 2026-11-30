from pages.base_page import BasePage

class LoginPage(BasePage):
    # Используем универсальные селекторы по тексту и типам, так как точных data-testid нет
    EMAIL_INPUT = 'input[type="email"], input[name="email"]'
    PASSWORD_INPUT = 'input[type="password"], input[name="password"]'
    SUBMIT_BUTTON = 'button:has-text("Login"), button[type="submit"]'

    def login(self, email: str, password: str):
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)