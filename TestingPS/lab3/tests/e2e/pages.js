export class ShopPage {
  constructor(page) {
    this.page = page
    this.authLink = page.getByRole('link', { name: 'Вход и регистрация' })
    this.logoutButton = page.getByRole('button', { name: 'Выйти' })
  }

  async open() {
    await this.page.goto(process.env.SHOP_TEST_URL)
  }

  async register({ name, email, password }) {
    await this.authLink.click()
    await this.page.locator('label[for="tab-register"]').click()
    await this.page.getByRole('textbox', { name: 'Имя' }).fill(name)
    await this.fillCredentials(email, password)
    await this.page.getByRole('button', { name: 'Зарегистрироваться' }).click()
  }

  async login({ email, password }) {
    await this.authLink.click()
    await this.fillCredentials(email, password)
    await this.page.getByRole('button', { name: 'Войти', exact: true }).click()
  }

  async fillCredentials(email, password) {
    await this.page.getByRole('textbox', { name: 'Email' }).fill(email)
    await this.page.getByLabel('Пароль', { exact: true }).fill(password)
  }

  async logout() {
    await this.logoutButton.click()
  }
}

export class CatalogPage {
  constructor(page) {
    this.page = page
    this.searchBox = page.getByRole('searchbox', { name: 'Поиск пластинки' })
    this.cards = page.locator('#catalog article')
  }

  async search(query) {
    await this.searchBox.fill(query)
  }

  async select(title) {
    await this.cards.filter({ has: this.page.getByRole('heading', { name: title }) })
      .getByRole('button', { name: 'Купить', exact: true }).click()
  }

  async addToCart() {
    await this.page.getByRole('button', { name: 'Добавить в корзину' }).click()
  }
}

export class CheckoutPage {
  constructor(page) {
    this.page = page
    this.cartLink = page.getByRole('link', { name: /^Корзина/ })
    this.receipt = page.getByRole('heading', { name: /^Заказ №\d+ оформлен$/ })
  }

  async openCart() {
    await this.cartLink.click()
  }

  async setQuantity(title, quantity) {
    await this.page.getByRole('combobox', { name: `Количество: ${title}` }).selectOption(String(quantity))
  }

  async placeOrder() {
    await this.page.getByRole('button', { name: 'Оформить заказ' }).click()
  }
}
