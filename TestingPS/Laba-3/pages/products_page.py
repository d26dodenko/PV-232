
from .base_page import BasePage
from .test_data import normalize_search_term


class ProductsPage(BasePage):
    def search(self, phrase):
        self.page.locator("#search_product").fill(
            normalize_search_term(phrase)
        )
        self.page.locator("#submit_search").click()
        self.page.get_by_text(
            "Searched Products", exact=True
        ).wait_for(state="visible")

    def add_first_result(self):
        add_button = self.page.locator(
            ".productinfo a.add-to-cart"
        ).first

        add_button.scroll_into_view_if_needed()
        add_button.click()

        modal = self.page.locator(".modal-content")
        modal.wait_for(state="visible", timeout=20_000)

    def open_cart(self):
        # Берём ссылку именно из окна подтверждения добавления товара.
        view_cart_link = self.page.locator(
            ".modal-content a[href='/view_cart']"
        )

        view_cart_link.wait_for(state="visible", timeout=20_000)
        view_cart_link.click()

        self.page.wait_for_url("**/view_cart", timeout=20_000)
