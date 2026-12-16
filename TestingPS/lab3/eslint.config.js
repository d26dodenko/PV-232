export default [
  { ignores: ['dist/**', 'playwright-report/**', 'test-results/**', 'reports/**', 'evidence/**'] },
  {
    files: ['**/*.js'],
    languageOptions: { ecmaVersion: 'latest', sourceType: 'module' },
    rules: { 'no-unused-vars': ['error', { args: 'none' }], 'no-unreachable': 'error', 'no-dupe-keys': 'error', 'no-constant-binary-expression': 'error' }
  },
  {
    files: ['server/**/*.js', 'scripts/**/*.js', 'tests/**/*.js', 'playwright.config.js'],
    languageOptions: {
      globals: { Buffer: 'readonly', console: 'readonly', fetch: 'readonly', process: 'readonly', URL: 'readonly', URLSearchParams: 'readonly' }
    },
    rules: { 'no-undef': 'error' }
  }
]
