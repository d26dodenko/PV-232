from .base_page import BasePage


class CheckoutPage(BasePage):
    def proceed_to_checkout(self):
        self.page.locator("a.check_out").click()

    def place_order(self):
        self.page.locator('a[href="/payment"]').click()

    def pay(self, name, number, cvc, month, year):
        fields = {
            '[data-qa="name-on-card"]': name,
            '[data-qa="card-number"]': number,
            '[data-qa="cvc"]': cvc,
            '[data-qa="expiry-month"]': month,
            '[data-qa="expiry-year"]': year,
        }
        for selector, value in fields.items():
            self.page.locator(selector).fill(value)
        self.page.locator('[data-qa="pay-button"]').click()
