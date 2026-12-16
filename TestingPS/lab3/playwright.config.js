import { defineConfig } from '@playwright/test'

export default defineConfig({
  testDir: './tests/e2e',
  globalSetup: './tests/e2e/setup.js',
  reporter: [['list'], ['html', { open: 'never' }], ['junit', { outputFile: 'test-results/playwright.xml' }]],
  use: {
    channel: process.env.SHOP_BROWSER_CHANNEL || undefined,
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure'
  }
})
