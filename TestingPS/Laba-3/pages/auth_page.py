from .base_page import BasePage


class AuthPage(BasePage):
    def signup_start(self, name, email):
        self.page.locator('[data-qa="signup-name"]').fill(name)
        self.page.locator('[data-qa="signup-email"]').fill(email)
        self.page.locator('[data-qa="signup-button"]').click()

    def complete_signup(self, password, name, surname):
        self.page.locator("#id_gender1").check()
        self.page.locator("#password").fill(password)
        self.page.locator("#days").select_option("10")
        self.page.locator("#months").select_option("5")
        self.page.locator("#years").select_option("1999")
        self.page.locator("#first_name").fill(name)
        self.page.locator("#last_name").fill(surname)
        self.page.locator("#address1").fill("Main Street 10")
        self.page.locator("#country").select_option(label="United States")
        self.page.locator("#state").fill("California")
        self.page.locator("#city").fill("Los Angeles")
        self.page.locator("#zipcode").fill("90001")
        self.page.locator("#mobile_number").fill("5551234567")
        self.page.locator('[data-qa="create-account"]').click()

    def continue_after_signup(self):
        self.page.locator('[data-qa="continue-button"]').click()

    def login(self, email, password):
        self.page.locator('[data-qa="login-email"]').fill(email)
        self.page.locator('[data-qa="login-password"]').fill(password)
        self.page.locator('[data-qa="login-button"]').click()

    def login_error(self):
        return self.page.locator('form[action="/login"] p').inner_text()
