import { test, expect } from '@playwright/test';
import { ShopPage } from './pages/ShopPage.js';
import fs from 'node:fs/promises';

test.afterEach(async ({ page }, info) => {
  await fs.mkdir('results/screenshots', { recursive: true });
  await page.screenshot({ path: `results/screenshots/${info.title.split(' ')[0]}.png`, fullPage: true });
});

async function authenticated(page) {
  const shop = new ShopPage(page);
  const email = `renat-${Date.now()}-${Math.random().toString(16).slice(2)}@example.test`;
  await page.request.post('http://127.0.0.1:5050/api/users/register', {
    data: { fullName: 'Renat Dasania', email, password: 'StudyPass123' },
  });
  await shop.login(email);
  return shop;
}

test('E2E01 registration', async ({ page }) => {
  await new ShopPage(page).register(`register-${Date.now()}@example.test`);
  await expect(page.getByRole('heading', { name: 'Login', exact: true })).toBeVisible();
});

test('E2E02 login', async ({ page }) => {
  await authenticated(page);
  expect(await page.evaluate(() => localStorage.getItem('token'))).toBeTruthy();
});

test('E2E03 product search', async ({ page }) => {
  await page.goto('/products');
  await expect(page.getByRole('heading', { name: 'Classic Shirt' })).toBeVisible();
  await page.getByRole('textbox', { name: 'Search products' }).fill('blue');
  await expect(page.getByRole('heading', { name: 'Blue Jeans' })).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Classic Shirt' })).toHaveCount(0);
  await page.getByRole('textbox', { name: 'Search products' }).fill('absent-product');
  await expect(page.getByRole('button', { name: 'Add Cart' })).toHaveCount(0);
});

test('E2E04 add to cart', async ({ page }) => {
  const shop = await authenticated(page);
  await shop.addShirt();
  await expect(page.getByRole('button', { name: /Proceed to Checkout/ })).toBeVisible();
});

test('E2E05 order checkout', async ({ page }) => {
  const shop = await authenticated(page);
  await shop.addShirt();
  await shop.checkout();
  const token = await page.evaluate(() => localStorage.getItem('token'));
  const cart = await page.request.get('http://127.0.0.1:5050/api/cart', { headers: { Authorization: `Bearer ${token}` } });
  expect(await cart.json()).toEqual([]);
});

test('E2E06 logout and protected route', async ({ page }) => {
  await authenticated(page);
  await page.getByRole('button', { name: 'Logout', exact: true }).click();
  await expect(page).toHaveURL(/\/login$/);
  expect(await page.evaluate(() => localStorage.getItem('token'))).toBeNull();
  await page.goto('/cart');
  await expect(page).toHaveURL(/\/login$/);
});
