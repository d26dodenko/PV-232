import { defineConfig } from '@playwright/test';

const python = process.env.LAB_PYTHON || 'python';
export default defineConfig({
  testDir: './e2e',
  timeout: 30000,
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [['list'], ['html', { outputFolder: 'results/playwright-report', open: 'never' }],
    ['json', { outputFile: 'results/playwright.json' }]],
  outputDir: 'results/playwright-artifacts',
  use: { baseURL: 'http://127.0.0.1:5173', viewport: { width: 1280, height: 900 },
    screenshot: 'only-on-failure', trace: 'retain-on-failure' },
  webServer: [
    { command: `"${python}" -m backend.app`, url: 'http://127.0.0.1:5050/api/health', reuseExistingServer: false },
    { command: 'npm run dev', url: 'http://127.0.0.1:5173', reuseExistingServer: false },
  ],
});
