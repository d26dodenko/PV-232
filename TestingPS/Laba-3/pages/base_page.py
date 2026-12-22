
import os


class BasePage:
    """Common browser actions shared by all Page Objects."""

    def __init__(self, page):
        self.page = page
        self.base_url = os.getenv(
            "BASE_URL", "https://automationexercise.com"
        ).rstrip("/")

    def open(self, path="/"):
        """Open a path relative to the configured application URL."""
        response = self.page.goto(
            f"{self.base_url}{path}",
            wait_until="commit",
            timeout=45_000,
        )
        self.page.locator("body").wait_for(state="visible")
        return response

    def click_text(self, text):
        """Click the first exact-text match."""
        self.page.get_by_text(text, exact=True).first.click()
