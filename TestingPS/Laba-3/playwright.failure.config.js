import { defineConfig } from '@playwright/test';
import config from './playwright.config.js';

export default defineConfig({ ...config, testDir: './demonstrations',
  testMatch: 'intentional-failure.spec.js',
  reporter: [['list'], ['html', { outputFolder: 'results/failure-report', open: 'never' }]],
  outputDir: 'results/failure-artifacts',
});
