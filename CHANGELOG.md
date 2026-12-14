# Changelog

Изменения проекта записываются по версиям. Версии следуют
[Semantic Versioning](https://semver.org/): `MAJOR.MINOR.PATCH`.

## [Unreleased]

## [1.0.0] — первый релиз

- Гостевая книга на FastAPI с хранением сообщений в PostgreSQL.
- Настройки вынесены из кода; локальный пароль хранится в `.env`.
- Зависимости зафиксированы через `uv.lock`.
- Добавлены Dockerfile, Compose и постоянный том базы.
- Добавлены проверки Ruff и pytest в GitHub Actions.
- После успешного CI публикуются образы в GHCR.
- Добавлен `/version` для проверки выката и отката.
- Добавлены README и RUNBOOK.