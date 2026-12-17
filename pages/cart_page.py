from playwright.sync_api import Page
from .base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items = page.locator("[data-testid='cart-item']")
        self.checkout_btn = page.locator("button[data-testid='checkout-btn']")
        self.order_success_msg = page.locator("[data-testid='order-success']")

    def open_cart(self):
        self.navigate("/cart")

    def place_order(self):
        self.checkout_btn.click()
