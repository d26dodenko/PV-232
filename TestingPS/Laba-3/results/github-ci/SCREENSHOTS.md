# Скриншоты GitHub для отчёта

Открывать под своей учётной записью. Пароли, токены и личные данные показывать не нужно.

1. **Успешный pipeline:** https://github.com/dasanchik17/lab/actions/runs/46851556217 — вкладка Summary, зелёные пять стадий; ниже блок Artifacts. Сохранить `01-success.jpg` и при необходимости `02-artifacts.jpg`.
2. **Остановка после unit failure:** https://github.com/dasanchik17/lab/actions/runs/46850880940 — Summary: красный unit-lint-security, skipped build/integration/e2e, красный release-gate. Сохранить `03-unit-blocked.jpg`.
3. **Порог покрытия:** https://github.com/dasanchik17/lab/actions/runs/46850891012/job/143355011717 — раскрыть шаг Demonstrate coverage below 80 percent, чтобы были видны процент и требуемые 80%. Сохранить `04-coverage.jpg`.
4. **Безопасность:** https://github.com/dasanchik17/lab/actions/runs/46851012542/job/143355421024 — шаг Demonstrate High security finding должен быть красным. Подробный JSON находится в артефакте unit-coverage-security, файл intentional-security.json: B602, HIGH. Сохранить `05-security.jpg`.
5. **Защита ветки:** https://github.com/dasanchik17/lab/settings/branches — открыть Edit правила main. Показать Require a pull request before merging, Require status checks to pass, release-gate, Require branches to be up to date и Do not allow bypassing. Нижняя часть: Allow force pushes и Allow deletions выключены. Сохранить `06-protection.jpg` и `07-protection-lower.jpg`. Ничего менять и сохранять не нужно.

Положить изображения рядом с этим файлом и прислать их в чат для проверки и включения в README. До этого отчёт честно указывает, что скриншоты ещё не приложены.
