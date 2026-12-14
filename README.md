# Guestbook Capstone

Гостевая книга на FastAPI и PostgreSQL. Основа приложения — учебный
`guestbook-workshop`; в этом репозитории проект упакован для запуска,
тестирования, публикации версий в GHCR и локальной демонстрации отката.

## Запуск из исходного кода

Нужен Docker Desktop с запущенным движком.

1. Скопируйте `.env.example` в `.env`.
2. Замените `POSTGRES_PASSWORD` в `.env` своим паролем.
3. Выполните:

```bash
docker compose up --build -d
docker compose ps
curl http://localhost:8000/health
```

Приложение: http://localhost:8000. База данных хранится в томе Compose;
`docker compose down` останавливает стек, но сохраняет сообщения.
**Не используйте `docker compose down -v`, если данные нужны.**

## API

- `GET /` — приветствие;
- `GET /health` — проверка процесса;
- `GET /version` — версия запущенного образа (`dev` при локальной сборке);
- `GET /messages` — список сообщений;
- `POST /messages` — добавить сообщение:
  `{"author": "Имя", "text": "Текст"}`.

## Проверки и CI

```bash
uv sync --group dev
DATABASE_URL=postgresql://localhost/test uv run python -m pytest -q
uv run ruff check .
```

В GitHub Actions проверки запускаются при push в `main` и pull request.
После успешной проверки push в `main` публикует
`ghcr.io/dasha565/capstone:latest`. Тег вида `vX.Y.Z` публикует образ
с таким же тегом, если коммит тега находится в истории `main`.

## Локальный выкат опубликованной версии

Команды ниже предназначены для **Git Bash** в папке проекта. Для
скачивания образа без авторизации пакет GHCR должен быть публичным.
Пароль базы берётся из вашего локального `.env`, не из GitHub.

```bash
APP_IMAGE=ghcr.io/dasha565/capstone:v1.1.0 \
  docker compose up -d --no-build --pull always

curl http://localhost:8000/version
curl http://localhost:8000/messages
```

Для отката на предыдущую версию:

```bash
APP_IMAGE=ghcr.io/dasha565/capstone:v1.0.0 \
  docker compose up -d --no-build --pull always

curl http://localhost:8000/version
curl http://localhost:8000/messages
```

Образ приложения меняется, а том PostgreSQL сохраняется. Эта стратегия
пересоздаёт один контейнер приложения и допускает короткий перерыв
в обслуживании: это учебный локальный выкат, **не zero-downtime**.

Подробные действия при сбое — в [RUNBOOK.md](RUNBOOK.md). История версий —
в [CHANGELOG.md](CHANGELOG.md).