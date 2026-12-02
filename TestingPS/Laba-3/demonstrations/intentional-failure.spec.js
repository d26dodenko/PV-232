import { test, expect } from '@playwright/test';

test('Intentional failure demonstrates screenshot capture', async ({ page }) => {
  await page.goto('/products');
  // Заведомо неверное ожидание: демонстрационный товар существует.
  await expect(page.getByRole('heading', { name: 'Classic Shirt' })).toHaveCount(0);
});
