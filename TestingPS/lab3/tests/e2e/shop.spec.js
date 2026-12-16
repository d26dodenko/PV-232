import { randomUUID } from 'node:crypto'
import { expect, test } from '@playwright/test'
import { CatalogPage, CheckoutPage, ShopPage } from './pages.js'

const title = 'Очень Вкусный Человек'
const account = () => ({ name: 'Илья', email: `${randomUUID()}@example.test`, password: 'test-password' })

test('регистрация, выход и повторный вход', async ({ page }) => {
  const shop = new ShopPage(page)
  const user = account()
  await shop.open()
  await shop.register(user)
  await expect(shop.logoutButton).toBeVisible()
  await shop.logout()
  await expect(shop.authLink).toBeVisible()
  await shop.login(user)
  await expect(shop.logoutButton).toBeVisible()
  await shop.logout()
  await expect(shop.authLink).toBeVisible()
})

test('поиск показывает нужную пластинку или сообщение об отсутствии результатов', async ({ page }) => {
  const shop = new ShopPage(page)
  const catalog = new CatalogPage(page)
  await shop.open()
  await expect(catalog.cards).toHaveCount(4)
  await catalog.search('вкусный')
  await expect(catalog.cards).toHaveCount(1)
  await expect(catalog.cards.getByRole('heading')).toHaveText(title)
  await catalog.search('неизвестный релиз')
  await expect(page.getByRole('status')).toHaveText('Пластинки не найдены')
  await expect(catalog.cards).toHaveCount(0)
})

test('добавление пластинки в корзину и оформление заказа', async ({ page }, testInfo) => {
  const shop = new ShopPage(page)
  const catalog = new CatalogPage(page)
  const checkout = new CheckoutPage(page)
  await shop.open()
  await shop.register(account())
  await expect(shop.logoutButton).toBeVisible()
  await catalog.search('вкусный')
  await catalog.select(title)
  await catalog.addToCart()
  await expect(checkout.cartLink).toHaveText('Корзина (1)')
  await checkout.openCart()
  await checkout.setQuantity(title, 2)
  await checkout.placeOrder()
  await expect(checkout.receipt).toBeVisible()
  await expect(page.getByText(`${title} × 2`)).toBeVisible()
  await expect(page.getByText(/Итого: 9\s000 ₽/)).toBeVisible()
  await page.reload()
  await expect(checkout.receipt).toBeVisible()
  const receiptImage = testInfo.outputPath('purchase.png')
  await page.screenshot({ path: receiptImage })
  await testInfo.attach('Оформленный заказ', { path: receiptImage, contentType: 'image/png' })
  if (process.env.SHOP_DEMO === 'e2e') {
    await expect(checkout.receipt).toHaveText('Заказ не оформлен', { timeout: 1000 })
  }
  await shop.logout()
  await expect(shop.authLink).toBeVisible()
})
