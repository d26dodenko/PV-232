from playwright.sync_api import Page
from .base_page import BasePage

class AuthPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.name_input = page.locator("input[name='name']")
        self.email_input = page.locator("input[name='email']")
        self.password_input = page.locator("input[name='password']")
        self.submit_btn = page.locator("button[type='submit']")
        self.logout_btn = page.locator("button[data-testid='logout-btn']")
        self.user_profile = page.locator("[data-testid='user-profile']")

    def register(self, name: str, email: str, password: str):
        self.navigate("/register")
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_btn.click()

    def login(self, email: str, password: str):
        self.navigate("/login")
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_btn.click()

    def logout(self):
        self.logout_btn.click()
