from playwright.sync_api import Page


class CatalogPage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.url = base_url

    def open(self):
        self.page.goto(self.url)

    def search(self, query):
        self.page.get_by_role("searchbox").fill(query)
        self.page.get_by_role("button", name="Найти").click()

    def titles(self):
        return self.page.get_by_role("article").get_by_role("heading", level=2)

    def add(self, title):
        self.page.get_by_role("article", name=title, exact=True).get_by_role(
            "button", name="В корзину"
        ).click()


class AccountPage:
    def __init__(self, page: Page):
        self.page = page

    def register(self, username, password):
        self.page.get_by_role("link", name="Регистрация", exact=True).click()
        self.page.locator('[name="username"]').fill(username)
        self.page.locator('[name="password1"]').fill(password)
        self.page.locator('[name="password2"]').fill(password)
        self.page.get_by_role("button", name="Создать аккаунт").click()

    def login(self, username, password):
        self.page.locator('[name="username"]').fill(username)
        self.page.locator('[name="password"]').fill(password)
        self.page.get_by_role("button", name="Войти", exact=True).click()

    def logout(self):
        self.page.get_by_role("button", name="Выйти").click()


class CartPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.get_by_role("link", name="Корзина", exact=True).click()

    def line(self, title):
        return self.page.get_by_role("listitem").filter(
            has=self.page.get_by_role("heading", name=title, exact=True)
        )

    def checkout(self):
        self.page.get_by_role("button", name="Оформить заказ").click()
