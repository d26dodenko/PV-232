from playwright.sync_api import Page
from .base_page import BasePage

class CatalogPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.search_input = page.locator("input[placeholder*='Search']")
        self.search_btn = page.locator("button[data-testid='search-btn']")
        self.product_cards = page.locator("[data-testid='product-card']")
        self.add_to_cart_btn = page.locator("button[data-testid='add-to-cart']")

    def search_product(self, query: str):
        self.navigate("/")
        self.search_input.fill(query)
        self.search_btn.click()

    def add_first_product_to_cart(self):
        self.add_to_cart_btn.first.click()
