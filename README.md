# Лабораторные работы — Дасания Ренат

**Группа:** ПВ-232  
**Ветка для сдачи:** `dasania_renat`  
**Дата локальной подготовки:** 30.11.2026

В общей папке два предмета и пять работ. В каждой папке сохранены задание преподавателя, собственный отчёт и файлы решения. Все ссылки относительные: работают в этой структуре и после загрузки в свою ветку.

## Тестирование ПО — TestingPS

| Работа | Задание | Решение и запуск | Локальные результаты |
| --- | --- | --- | --- |
| Laba-1. Тест-кейсы и модульное тестирование | [Laba-1.md](TestingPS/Laba-1/Laba-1.md) | [Отчёт](TestingPS/Laba-1/README.md) | 21 pytest-тест пройден |
| Laba-2. Интеграционное и API-тестирование | [Laba-2.md](TestingPS/Laba-2/Laba-2.md) | [Отчёт и Postman](TestingPS/Laba-2/README.md) | 34 запроса, 107 проверок: 100 PASS, 7 FAIL; расхождения описаны |
| Laba-3. UI-тесты и CI/CD | [Laba-3.md](TestingPS/Laba-3/Laba-3.md) | [Отчёт и магазин](TestingPS/Laba-3/README.md) | 33 backend-теста; 6 E2E-сценариев; coverage backend 98,72%; CI GitHub — success; main защищена |

## Спецификация — Specification

| Работа | Задание | Решение и запуск | Локальные результаты |
| --- | --- | --- | --- |
| Laba-1. Оценка качества ПО | [Laba-1.md](Specification/Laba-1/Laba-1.md) | [Отчёт и калькулятор](Specification/Laba-1/README.md) | 22 теста пройдены; покрытие 100%; LOC 26; сложность 11 |
| Total. Проектирование ClinicSlot | [Total.md](Specification/Total/Total.md) | [Отчёт, схемы и ТЗ](Specification/Total/README.md) | 12 FR, 8 NFR, 3 архитектуры, команда и доска из 24 задач |

## Структура

```text
README.md
index.html
TestingPS/
  Laba-1/   — delivery.py, pytest, тест-кейсы
  Laba-2/   — Postman/Newman, API-кейсы и баг-репорты
  Laba-3/   — frontend, backend, unit/integration/E2E и CI
Specification/
  Laba-1/   — калькулятор, покрытие, сложность, доска задач
  Total/    — ClinicSlot: требования, архитектуры, ТЗ, план
.github/
  workflows/ci.yml
```

## Запуск и проверки

Работы независимы: запускать каждую из своей папки по инструкции в её отчёте. Общего набора pytest для всех работ нет. Нужны Python 3.10+ и Node.js 22; проверено с Python 3.12.6 и Node.js 22.22.0.

- **Тестирование, Laba-1:** установить `requirements.txt` в venv и выполнить `python -m pytest -v`.
- **Тестирование, Laba-2:** импортировать два JSON-файла из `LabAPI_Dasania` в Postman либо выполнить `npm ci`, затем `npm test` из папки работы. Сервис публичный, результаты могут меняться. Newman возвращает код 1 при сохранённых неуспешных assertions; это отражено в отчёте.
- **Тестирование, Laba-3:** установить Python-зависимости, выполнить `npm ci`, `npm ci --prefix frontend`, `npx playwright install chromium`. Команды lint, backend pytest, build и E2E приведены в отчёте. Перед E2E освободить порты 5050 и 5173: тесты сами запускают серверы.
- **Спецификация, Laba-1:** установить `requirements.txt`, запустить `python -m pytest -v --cov=calculator --cov-branch`, затем `python measure_metrics.py`.
- **Спецификация, Total:** открыть отчёт, ТЗ и `kanban.html`. Запуск приложения не требуется. Схемы доступны в SVG, PNG и редактируемом draw.io.

## Проверки и подтверждение выполнения

Файл [CI](.github/workflows/ci.yml) подготовлен для UI-работы. Скрипт [локального запуска](TestingPS/Laba-3/scripts/run_local_ci.py) 02.12.2026 успешно выполнил lint, unit, security, build, integration и E2E. Отдельно проверены три намеренных отказа gates; последующие стадии получили skipped. [Протоколы](TestingPS/Laba-3/results/local-ci/normal/summary.json).

Добавлен отдельный [титульный лист](Specification/Total/Титульный_лист.pdf), номер UI-задания сверён с main преподавателя, ссылки на тесты исправлены.

Выполнение Postman подтверждено: [Collection Runner, 02.12.2026](TestingPS/Laba-2/README.md), 107 проверок, 100 PASS и 7 FAIL, ошибок выполнения нет. Четыре скриншота включены в отчёт.

GitHub Actions в публичном `dasanchik17/lab` прошёл все пять стадий. Три намеренных отказа подтвердили блокировку сборки и release gate. Защита `main` требует Pull Request и успешный `release-gate`, действует на владельца и запрещает force push/удаление. [Прогоны и настройки](TestingPS/Laba-3/README.md). В отчёт включены девять скриншотов GitHub; подробные настройки защиты и результаты API сохранены отдельно.

Исходные задания сверены с основной веткой [репозитория преподавателя](https://github.com/d26dodenko/PV-232/tree/main). В API-файле Laba-2.md преподаватель оставил заголовок №3; он сохранён. Репозиторий преподавателя не изменялся. Доклады не входят в этот комплект и не выполнялись.
