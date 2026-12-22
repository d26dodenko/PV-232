# Лабораторная работа №3 — UI-автоматизация и CI/CD

## Объект тестирования

Для E2E-проверок используется готовый публичный интернет-магазин [Automation Exercise](https://automationexercise.com/). Собственное приложение не создаётся. UI-автоматизация написана на Python + Playwright, тесты запускаются через pytest, структура UI-кода организована по паттерну Page Object.

## Сценарии

- регистрация пользователя;
- вход и выход;
- поиск товара;
- добавление товара в корзину;
- оформление заказа;
- проверка отказа во входе с неверными учётными данными.

Для регистрации генерируется уникальный email, чтобы повторные запуски не конфликтовали с уже созданной учётной записью.

## Пирамида тестирования

| Уровень | Количество тестов | Назначение |
|---|---:|---|
| Unit | 15 | Быстрая проверка методов Page Object и функций подготовки тестовых данных с mock-объектами |
| Integration | 1 | Проверка HTTP-доступности публичного приложения и HTML-ответа |
| E2E | 2 | Проверка полного пользовательского пути и обработки неверных учётных данных |

Unit-тестов больше всего: они быстрые, изолированные и позволяют локализовать дефекты. Integration-тест проверяет доступность внешнего приложения. E2E-тестов меньше, поскольку они медленнее и зависят от сети и состояния стороннего демонстрационного сайта.

## Структура

- `pages/` — Page Object: общая базовая страница, авторизация, главная страница, каталог, оформление заказа и тестовые данные.
- `tests/unit/` — быстрые изолированные проверки.
- `tests/integration/` — интеграционная проверка доступности сайта.
- `tests/e2e/` — пользовательские сценарии Playwright.
- `.github/workflows/ci.yml` — CI workflow.
- `.coveragerc` — порог покрытия 80%.

## Локальный запуск (PyCharm / терминал)

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install -r requirements.txt
playwright install chromium

# Линтер
ruff check pages tests

# Unit + coverage gate
pytest tests/unit --cov=pages --cov-branch --cov-report=term-missing --cov-report=html

# Integration
pytest tests/integration -m external

# E2E
pytest tests/e2e -m external
```

Для другого тестового стенда можно задать переменную окружения `BASE_URL`. Integration и E2E требуют интернета и доступности публичного Automation Exercise.

## CI/CD и quality gates

Workflow запускается на каждый `push`, `pull_request` и вручную через `workflow_dispatch`.

1. `lint` проверяет Python-код Ruff.
2. `unit` выполняет unit-тесты и блокирует job при coverage ниже 80%.
3. `security` запускает Bandit и pip-audit. Найденные Bandit проблемы уровня medium/high и уязвимости зависимостей приводят к ненулевому коду завершения.
4. `build` зависит от `lint`, `unit` и `security`.
5. `integration` зависит от `build`.
6. `e2e` зависит от `integration`.

GitHub Actions автоматически помечает зависимые jobs как `skipped`, если обязательная предыдущая job завершилась неуспешно. Таким образом, ошибки на ранних этапах блокируют последующие стадии.

Coverage, JUnit XML и результаты E2E публикуются как GitHub Actions artifacts.

### Workflow badge

После создания GitHub-репозитория замени `OWNER/REPOSITORY` на свой логин и имя репозитория:

```markdown
[![CI](https://github.com/OWNER/REPOSITORY/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/REPOSITORY/actions/workflows/ci.yml)
```

### Branch protection

В GitHub открой Settings → Rules → Rulesets (или Branches → Branch protection rules, в зависимости от интерфейса). Создай правило для `main`, включи обязательные status checks и выбери проверки `Lint (Ruff)`, `Unit tests + coverage gate`, `Security audit`, `Build gate`, `Integration tests` и `E2E tests (Playwright)`. Названия должны совпадать с именами jobs из workflow. Если репозиторий не позволяет требовать все проверки из-за ограничений тарифа или видимости, зафиксируй фактически доступную настройку в отчёте.

## Скриншоты для отчёта

Сохраняй собственные скриншоты в `screenshots/`. Не используй изображения из чужой лабораторной и не выдавай примерные картинки за результаты своего запуска.

1. Успешный локальный unit-прогон с coverage.
2. Успешный GitHub Actions workflow.
3. Падающий unit job и `build` со статусом `skipped`.
4. Coverage ниже 80% и заблокированный `build`.
5. Bandit: найденная демонстрационная проблема и заблокированный `build`.
6. Настроенное правило Branch Protection для `main`.
7. README с действующим badge.

Для скриншотов 3–5 используй временную отдельную ветку или временный коммит. После фиксации скриншотов удали тестовую ошибку/небезопасную конструкцию, восстанови порог 80% и добейся успешного итогового запуска. Не оставляй демонстрационные дефекты в основной ветке.

## Ограничения

Тестируется внешний демонстрационный сайт, поэтому E2E и integration могут зависеть от доступности сайта, сети, CAPTCHA, ограничений частоты запросов и изменений интерфейса. Такие сбои нужно отличать от дефектов тестируемого кода. Скриншоты и фактические результаты запусков добавляются после выполнения на собственном компьютере и GitHub.
