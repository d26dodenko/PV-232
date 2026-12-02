# Лабораторная работа №3 — UI-тесты и CI/CD

**Студент:** Дасания Ренат  
**Группа:** ПВ-232  
**Дата:** 30.11.2026

[Задание](Laba-3.md) · [Источник и изменения](SOURCE.md) · [Page Object](e2e/pages/ShopPage.js) · [E2E-тесты](e2e/shop.spec.js) · [CI](https://github.com/dasanchik17/lab/blob/main/.github/workflows/ci.yml)

[![Shop quality gates](https://github.com/dasanchik17/lab/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/dasanchik17/lab/actions/workflows/ci.yml)

CI, badge и защита ветки относятся к личному проверочному репозиторию `dasanchik17/lab`, ветка `main`. Настройки защиты не переносятся при копировании файлов в репозиторий преподавателя.

## Цель и объект

Автоматизировать шесть пользовательских сценариев магазина и подготовить пайплайн с блокирующими quality gates. Номер работы сверён с заданием в основной ветке преподавателя: №3.

Основа интерфейса — React/TypeScript frontend [edgistify-Assignment](https://github.com/Sajid788/edgistify-Assignment), указанный в задании. Локальная адаптация и собственный Flask backend описаны в [SOURCE.md](SOURCE.md). Моки сетевых ответов в E2E не используются: браузер обращается к Vite proxy и реальному HTTP API. Каталог из трёх товаров фиксирован, пользователи, корзины и заказы хранятся в памяти процесса. Реальных платежей и внешних заказов нет.

## 1. UI-автоматизация

| ID | Сценарий | Основные шаги | Проверяемый результат |
| --- | --- | --- | --- |
| E2E01 | Регистрация | Заполнить имя, email и пароль, отправить форму | API создаёт пользователя, переход на Login |
| E2E02 | Вход | Создать тестовую учётную запись, войти через UI | Токен сохранён, видна кнопка Logout |
| E2E03 | Поиск | Ввести blue, затем отсутствующее название | Найден только Blue Jeans; по отсутствующему названию товаров нет |
| E2E04 | Корзина | Войти, найти Classic Shirt, добавить, открыть Cart | HTTP 201; товар и кнопка оформления видны |
| E2E05 | Заказ | Добавить товар, заполнить адрес, подтвердить | Показаны подтверждение и адрес, API возвращает пустую корзину |
| E2E06 | Выход | Нажать Logout, открыть /cart | Токен удалён, закрытый маршрут перенаправляет на Login |

Предусловие: зависимости установлены, порты 5050 и 5173 свободны. Каждый тест имеет отдельный browser context и собственный email. Для сценариев после регистрации пользователь создаётся через API, а вход выполняется через интерфейс: это сокращает повторение одного сценария и сохраняет UI-проверку входа. Тест регистрации отдельно проверяет саму форму.

Паттерны: Page Object скрывает локаторы и последовательности действий; pytest fixtures и отдельные экземпляры Shop изолируют backend-тесты. Используются явные ожидания Playwright, привязка к ролям и областям страницы. При поиске Cart локатор ограничен navigation, потому что такая ссылка есть и в footer.

Артефакты: успешный HTML-отчёт можно сформировать при повторном запуске; сохранены [JSON](results/playwright.json), [протокол](e2e_results.txt), [скриншот заказа](results/screenshots/E2E05.png). Для неуспешного прогона сохраняются screenshot и trace. [Пример реального падения до исправления локатора](results/failure-examples/checkout-locator-before-fix.png) и [его протокол](results/failure-examples/before-fix.txt): заказ был оформлен, но тест ошибочно искал точный текст без подписи «Shipping Address». Локатор уточнён без ослабления проверки адреса.

![Подтверждение заказа в успешном E2E-прогоне](results/screenshots/E2E05.png)

## 2. Пирамида тестирования

| Уровень | Количество | Содержание | Обоснование |
| --- | --- | --- | --- |
| Unit | 27 | Регистрация, хеширование, вход, токен, количество 1–99, размеры, корзина, итог заказа, изоляция пользователей | Быстро локализуют ошибки бизнес-правил |
| Integration | 6 | Flask routing, JSON, статусы, авторизация, каталог, CRUD корзины и создание заказа | Проверяют связку контроллеров и бизнес-логики без браузера |
| E2E | 6 | Ключевые пользовательские пути | Дороже по времени; подтверждают работу браузера, маршрутов и реального сервера вместе |

```mermaid
flowchart TD
  E[E2E: 6 браузерных сценариев] --> I[Integration: 6 тестов HTTP-контракта]
  I --> U[Unit: 27 проверок бизнес-логики]
```

Итого 33 pytest-проверки и 6 браузерных тестов. Основа пирамиды шире вершины; время и стабильность обратной связи позволяют запускать unit/lint на каждом push. Покрытие измеряется для Python backend. Покрытие TypeScript frontend инструментально не измерялось; браузерные сценарии не заменяют этот показатель.

## 3. CI/CD и quality gates

Конфигурация [`.github/workflows/ci.yml`](https://github.com/dasanchik17/lab/blob/main/.github/workflows/ci.yml) находится в личном проверочном репозитории. Триггеры — каждый push и pull_request, а также ручной workflow_dispatch. Сохранение файла локально не является событием GitHub CI.

Последовательность:

```mermaid
flowchart LR
  U[Unit + lint + Bandit] --> B[Build]
  B --> I[Integration]
  I --> E[E2E]
  E --> R[Release gate]
```

- Unit stage проверяет покрытие domain с ветвями: `--cov-fail-under=80`.
- Bandit `-lll` останавливает job при High severity — максимальном уровне Bandit. Сканируется только `backend`, демонстрационный опасный образец туда не входит.
- `needs` не допускает build после неуспешного первого job, integration после неуспешной сборки, E2E после неуспешной интеграции. Итоговый release-gate выполняется всегда и возвращает ошибку, если E2E не прошли.
- Coverage, JUnit, security JSON и Playwright HTML публикуются через upload-artifact, в том числе при падениях проверок.
- Release-gate только обозначает допуск артефакта к выпуску. Развёртывание и публикация магазина не настроены и не выполнялись.

### Фактические локальные проверки блокировки

Скрипт [check_gate_failures.py](scripts/check_gate_failures.py) запускает три намеренно неуспешные проверки и допускает build только при exit code 0.

| Случай | Фактический результат | Build в локальной последовательности |
| --- | --- | --- |
| Намеренно упавший unit-тест | exit code 1 | skipped |
| Недостаточное покрытие | 46,03% < 80%, exit code 1 | skipped |
| Опасный shell-вызов в статическом образце | Bandit B602, High, exit code 1 | skipped |

[Машиночитаемый итог](results/gate-demonstrations/summary.json), [лог unit failure](results/gate-demonstrations/unit_failure.txt), [лог coverage](results/gate-demonstrations/coverage_below_80.txt), [лог security](results/gate-demonstrations/high_severity_security.txt).

![Локальные результаты блокирующих проверок](results/gate-demonstrations/local-gates.png)

Образец `insecure_fixture.py.txt` только анализируется Bandit и не выполняется. Демонстрационные ошибки отделены от штатного набора тестов. Порог покрытия проверяется запуском одного теста с реальным измерением.

### Подтверждённые GitHub Actions и защита main — 02.12.2026

При окончательной сверке правило защиты представлено активным Ruleset `main` (ID 28554185). [Повторная проверка действующих правил и последнего CI](results/github-ci/final-audit.json) подтверждает обязательный Pull Request, актуальность ветки, `release-gate` от GitHub Actions и запрет удаления/force push. Ранее сохранённые ответы branch-protection относятся к исходной настройке до преобразования в Ruleset.

Репозиторий `dasanchik17/lab` публичный. Защита `main` включена и повторно прочитана через GitHub REST API: [настройки защиты](results/github-ci/branch-protection-verified.json). Требуются Pull Request, актуальная ветка и успешный `release-gate` именно от приложения GitHub Actions. Правило действует также на владельца. Принудительный push и удаление ветки запрещены. Обязательное одобрение другим человеком не задано: репозиторий индивидуальный.

| Прогон | Результат | Build / integration / E2E | Release gate |
| --- | --- | --- | --- |
| [Штатный CI](https://github.com/dasanchik17/lab/actions/runs/46851556217) | success | все success | success |
| [Ошибка unit-теста](https://github.com/dasanchik17/lab/actions/runs/46850880940) | ожидаемый failure | skipped | failure |
| [Покрытие ниже 80%](https://github.com/dasanchik17/lab/actions/runs/46850891012) | ожидаемый failure | skipped | failure |
| [High-находка Bandit](https://github.com/dasanchik17/lab/actions/runs/46851012542) | ожидаемый failure | skipped | failure |

[Сохранённые результаты API: jobs, ошибочные шаги и артефакты](results/github-ci/verified-runs.json). Штатный запуск опубликовал четыре артефакта: `unit-coverage-security`, `shop-build`, `integration`, `playwright`; API подтвердил, что они не истекли на момент проверки.

Итоговый job выполняется с `if: always()` и проверяет успешность E2E. Поэтому пропущенные после сбоя стадии не превращают обязательный итог в успешный. CI запускается на каждом push и Pull Request, включая изменения документации: обязательная проверка не зависает из-за фильтра путей.

Девять скриншотов GitHub предоставлены студентом и сохранены без изменений. Снимки настроек подтверждают активное правило main без исключений, обязательный Pull Request, release-gate от GitHub Actions, актуальность ветки и запрет удаления/force push. Подробные параметры также сохранены в ответах API. На успешном прогоне видно количество артефактов — четыре; отдельный снимок их списка не приложен. Запрет прямого push отдельно нарушающей операцией не проверялся; настройки подтверждены повторным чтением API.

### Скриншоты GitHub

![Успешный CI: пять зелёных стадий, четыре артефакта](results/github-ci/01-success.png)

Успешный CI: пять зелёных стадий, четыре артефакта.

![Ошибка unit-теста: build, integration и E2E пропущены, release-gate завершился ошибкой](results/github-ci/03-unit-blocked.png)

Ошибка unit-теста: build, integration и E2E пропущены, release-gate завершился ошибкой.

![Проверка покрытия: 46% меньше обязательных 80%, CI остановлен](results/github-ci/04-coverage.png)

Проверка покрытия: 46% меньше обязательных 80%, CI остановлен.

![Демонстрационная проверка Bandit завершилась с кодом 1; подробности записаны в JSON-артефакт](results/github-ci/05-security.png)

Демонстрационная проверка Bandit завершилась с кодом 1; подробности записаны в JSON-артефакт.

![Правило защиты main применяется к одной ветке; подробные параметры подтверждены API](results/github-ci/06-protection.png)

Правило защиты main применяется к одной ветке; подробные параметры подтверждены API.

![Активное правило для main, список исключений пуст](results/github-ci/07-protection-active.png)

Активное правило для main, список исключений пуст.

![Обязательные Pull Request и проверки; запрет удаления и force push](results/github-ci/08-protection-rules.png)

Обязательные Pull Request и проверки; запрет удаления и force push.

![Настройки Pull Request: ноль обязательных одобрений](results/github-ci/09-pull-request-settings.png)

Настройки Pull Request: ноль обязательных одобрений.

![Обязательный release-gate от GitHub Actions и актуальность ветки](results/github-ci/10-required-release-gate.png)

Обязательный release-gate от GitHub Actions и актуальность ветки.

## 4. Локальные результаты

- Pytest: **33 passed**, покрытие всего backend с ветвями **98,72%**; `domain.py` — **100%**.
- Lint и production build: прошли.
- Bandit: backend проходит порог High severity; [полный JSON](results/bandit.json).
- E2E: **6 passed (45.7s)**; итог зафиксирован в [e2e_results.txt](e2e_results.txt) и [playwright.json](results/playwright.json).
- Три намеренно неуспешные проверки gates заблокированы, как ожидается.

Окружение: Windows, Python 3.12.6, Node.js 22.22.0, Chromium из установленной версии Playwright. Источник чисел покрытия — [coverage.json](results/coverage.json), протокол pytest — [test_results.txt](test_results.txt).

## Повторная локальная проверка 02.12.2026

Скрипт [run_local_ci.py](scripts/run_local_ci.py) последовательно выполнил lint, 27 unit-тестов с порогом покрытия 80%, Bandit, сборку, 6 интеграционных тестов и 6 браузерных E2E. Все штатные стадии прошли. Release gate означает только допуск по проверкам: публикация приложения не выполняется.

- [Итог штатного запуска](results/local-ci/normal/summary.json).
- [Unit и покрытие](results/local-ci/normal/unit.txt), [security](results/local-ci/normal/security.txt), [сборка](results/local-ci/normal/build.txt).
- [Интеграционные тесты](results/local-ci/normal/integration.txt), [браузерные тесты](results/local-ci/normal/e2e.txt).
- [Падение unit → build skipped](results/local-ci/unit-failure/summary.json).
- [Покрытие ниже 80% → build skipped](results/local-ci/low-coverage/summary.json).
- [High-находка Bandit → build skipped](results/local-ci/security-failure/summary.json).

Команды выполняются из папки лабораторной после установки зависимостей:

```powershell
.\.venv\Scripts\python.exe scripts/run_local_ci.py
.\.venv\Scripts\python.exe scripts/run_local_ci.py --demonstration unit-failure
.\.venv\Scripts\python.exe scripts/run_local_ci.py --demonstration low-coverage
.\.venv\Scripts\python.exe scripts/run_local_ci.py --demonstration security-failure
```

У трёх демонстрационных команд ненулевой код завершения ожидаем: это доказательство отклонения ошибки, а не неисправность скрипта. Опасный образец только анализируется и не выполняется.

## 5. Воспроизведение в Windows

Из корня общей папки:

```powershell
cd TestingPS/Laba-3
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm ci
npm ci --prefix frontend
npx playwright install chromium
npm run lint
.\.venv\Scripts\python.exe -m pytest -v --cov=backend --cov-branch --cov-fail-under=80 --cov-report=html:results/coverage
.\.venv\Scripts\python.exe -m bandit -r backend -lll
npm run build
$env:LAB_PYTHON = (Resolve-Path '.\.venv\Scripts\python.exe').Path
npm run test:e2e
```

E2E самостоятельно запускают и останавливают серверы, поэтому до команды порты 5050 и 5173 должны быть свободны. Для ручного открытия магазина в двух терминалах из папки работы:

```powershell
# Терминал 1
.\.venv\Scripts\python.exe -m backend.app
```

```powershell
# Терминал 2
npm run dev
```

Адрес: `http://127.0.0.1:5173`. Пользователь регистрируется в интерфейсе; тестовые данные исчезают при перезапуске backend.

Для повторения негативных демонстраций:

```powershell
.\.venv\Scripts\python.exe scripts/check_gate_failures.py
npm run test:e2e:failure
```

Последняя команда должна упасть: она проверяет намеренно неверное ожидание для существующего товара и сохраняет screenshot/trace отдельно в `results/failure-artifacts`.

Демонстрация выполнена: **1 failed**, как и ожидалось. [Отдельный протокол](results/intentional_failure.txt). HTML-отчёт намеренного падения можно сформировать при повторном запуске. Этот тест не входит в шесть штатных E2E и не изменяет их успешный результат.

## 6. Контрольные вопросы

**1. Что такое пирамида тестирования?** Распределение проверок с большим числом быстрых unit-тестов, меньшим числом интеграционных и небольшим набором E2E. Снижает стоимость сопровождения и ускоряет диагностику.

**2. Какие паттерны UI-автоматизации известны?** Page Object, Component Object, Screenplay, data-driven tests и fixtures. Здесь Page Object выделяет пользовательские действия, а тесты содержат проверяемые сценарии.

**3. Что такое quality gates?** Обязательные условия перехода между стадиями. Здесь это успешные тесты, coverage ≥ 80%, отсутствие High-находок Bandit и успешная сборка.

**4. Почему уровни запускаются на разных стадиях?** Unit и lint дают самую быструю обратную связь; integration проверяет совместимость компонентов после сборки, E2E — сквозные сценарии перед допуском к выпуску. Данный workflow последовательно выполняет все уровни на каждом push и Pull Request в личном проверочном репозитории.

## Вывод и ограничения

Автоматизация проверяет бизнес-правила, HTTP-контракт и шесть ключевых сценариев магазина. Page Object уменьшает дублирование локаторов, отдельные данные тестов предотвращают взаимное влияние. Последовательные gates позволяют обнаружить дефект до сборки или выпуска; недостаточно просто опубликовать отчёт и проигнорировать код завершения.

Ограничения стенда: данные в памяти, нет настоящих платежей, проверки нагрузок и production-развёртывания, токен хранится в localStorage как в исходном frontend. Серверный logout с отзывом токена не реализован; проверяется завершение браузерной сессии. Для настоящего магазина потребовались бы БД, серверное управление сессиями, усиленная валидация и отдельная проверка безопасности. Удалённые прогоны CI и настройки защиты подтверждены API; скриншоты GitHub приложены; подробные параметры защиты сохранены в JSON API.

[К общей таблице](../../README.md)
