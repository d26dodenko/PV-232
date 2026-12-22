from .base_page import BasePage


class HomePage(BasePage):
    def open_home(self):
        self.open("/")

    def open_signup_login(self):
        login_link = self.page.locator(
            'a[href="/login"]:visible'
        ).first
        login_link.click()
        self.page.wait_for_url("**/login", timeout=20_000)

    def logout(self):
        self.page.locator('a[href="/logout"]').click()

    def open_products(self):
        self.page.locator('a[href="/products"]').click()
