# Лабораторные работы по тестированию и спецификации ПО

**Письменный Антон, группа ПВ-232**

| Дисциплина | Лабораторная работа | Тема |
|---|---|---|
| Тестирование ПС | [№ 1. Модульное тестирование](TestingPS/lab1/README.md) | Расчёт стоимости запросов к модели в GameForge |
| Тестирование ПС | [№ 2. Интеграционное и API-тестирование](TestingPS/lab2/README.md) | Проверка сервиса бронирования Restful-Booker в Postman |
| Тестирование ПС | [№ 3. UI-тесты и CI/CD](TestingPS/lab3/README.md) | Учебная книжная витрина по каталогу «Переплёта». [![CI лабораторной № 3](https://github.com/d26dodenko/PV-232/actions/workflows/ci.yml/badge.svg?branch=pismennyi_anton%2Fall&event=push)](https://github.com/d26dodenko/PV-232/actions/workflows/ci.yml?query=branch%3Apismennyi_anton%2Fall+event%3Apush) |
| Спецификация ПО | [№ 1. Оценка качества ПО](Specification/lab1/README.md) | Игра «Морской бой» на Python и Pygame |
| Спецификация ПО | [№ 2. Требования и архитектура](Specification/lab2/README.md) | Платформа для публикации и чтения книг «Переплёт» |

Команда `python -m pytest -q` в корне запускает тесты первых работ по обеим дисциплинам. Для них нужны pytest и Pygame. У третьей работы по тестированию отдельное окружение с Django и Playwright. Команды запуска приведены в её отчёте.

## Доклады на 5 минут

| Дисциплина | Тема | Материалы |
|---|---|---|
| Тестирование ПС | Антипаттерны автоматизации тестирования | [DOCX](TestingPS/reports/test-automation-antipatterns.docx), [Markdown](TestingPS/reports/test-automation-antipatterns.md) |
| Спецификация ПО | Сервис-ориентированная архитектура и её отличие от микросервисов | [DOCX](Specification/reports/soa-and-microservices.docx), [Markdown](Specification/reports/soa-and-microservices.md) |
