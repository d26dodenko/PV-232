import { expect } from '@playwright/test';

/** Page Object: действия пользователя без подмены HTTP-ответов. */
export class ShopPage {
  constructor(page) { this.page = page; }

  async register(email) {
    await this.page.goto('/signup');
    await this.page.getByPlaceholder('Name', { exact: true }).fill('Renat Dasania');
    await this.page.getByPlaceholder('Email', { exact: true }).fill(email);
    await this.page.getByPlaceholder('Password', { exact: true }).fill('StudyPass123');
    await this.page.getByRole('button', { name: 'Sign Up', exact: true }).click();
    await expect(this.page).toHaveURL(/\/login$/);
  }

  async login(email) {
    await this.page.goto('/login');
    await this.page.locator('input[type="email"]').fill(email);
    await this.page.locator('input[type="password"]').fill('StudyPass123');
    await this.page.getByRole('button', { name: 'Login', exact: true }).click();
    await expect(this.page).toHaveURL('http://127.0.0.1:5173/');
    await expect(this.page.getByRole('button', { name: 'Logout' })).toBeVisible();
  }

  async addShirt() {
    await this.page.goto('/products');
    await this.page.getByRole('textbox', { name: 'Search products' }).fill('Classic Shirt');
    const response = this.page.waitForResponse(r => r.url().endsWith('/api/cart/add') && r.request().method() === 'POST');
    await this.page.getByRole('button', { name: 'Add Cart', exact: true }).click();
    expect((await response).status()).toBe(201);
    await this.page.getByRole('navigation').getByRole('link', { name: 'Cart', exact: true }).click();
    await expect(this.page.getByText('Classic Shirt', { exact: true })).toBeVisible();
  }

  async checkout() {
    await this.page.getByRole('button', { name: /Proceed to Checkout/ }).click();
    for (const [name, value] of Object.entries({ firstName: 'Renat', lastName: 'Dasania',
      email: 'renat@example.test', address: 'Study street 1', city: 'Moscow', pinCode: '123456' })) {
      await this.page.locator(`input[name="${name}"]`).fill(value);
    }
    await this.page.getByRole('button', { name: 'Place Order', exact: true }).click();
    await expect(this.page.getByRole('heading', { name: 'Order Placed Successfully!' })).toBeVisible();
    await expect(this.page.locator('p').filter({ hasText: 'Shipping Address:' })).toContainText('Study street 1, Moscow, 123456');
  }
}
