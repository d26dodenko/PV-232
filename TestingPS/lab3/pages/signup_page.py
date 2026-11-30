from pages.base_page import BasePage

class SignupPage(BasePage):
    NAME_INPUT = 'input[name="name"], input[placeholder*="Name"]'
    EMAIL_INPUT = 'input[type="email"], input[name="email"]'
    PASSWORD_INPUT = 'input[type="password"], input[name="password"]'
    SUBMIT_BUTTON = 'button:has-text("Register"), button:has-text("Sign Up"), button[type="submit"]'

    def register(self, name: str, email: str, password: str):
        self.fill(self.NAME_INPUT, name)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)