# Media Analytics Tomsk

Инфраструктурный backend системы аналитики СМИ Томской области. Этап содержит
асинхронный API, PostgreSQL, Redis, Celery и архитектурные слои. Авторизация,
пользователи, парсеры, аналитика и AI намеренно не реализованы.

## Стек

Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2 Async, Alembic,
PostgreSQL 16, Redis, Celery, Uvicorn, Docker Compose.

## Запуск

```bash
cp .env.example .env
docker compose up --build
```

После запуска:

- API: <http://localhost:8000>;
- Swagger: <http://localhost:8000/docs>;
- OpenAPI: <http://localhost:8000/openapi.json>;
- health: <http://localhost:8000/health/all>.

Compose запускает `backend`, `postgres`, `redis`, `celery-worker` и
`celery-beat`. Backend применяет миграции до старта Uvicorn. Остановка:

```bash
docker compose down
```

## Локальная разработка

Команды выполняются из `backend`:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Перед локальным запуском укажите в `.env` адреса PostgreSQL и Redis с host
`localhost`.

## Миграции

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
alembic downgrade -1
```

Все ORM-модели импортируются в `alembic/env.py`; целевая metadata — `Base.metadata`.

## Celery

```bash
celery -A app.workers.celery_app:celery_app worker --loglevel=INFO
celery -A app.workers.celery_app:celery_app beat --loglevel=INFO
```

Задача `app.workers.tasks.ping` регистрируется worker и запускается beat каждые
пять минут.

## Проверки качества

```bash
pytest
ruff check app tests alembic
ruff format --check app tests alembic
mypy --strict app
alembic upgrade head
```

## Структура

```text
backend/
  alembic/             миграции PostgreSQL
  app/
    api/v1/            HTTP-маршруты
    core/              настройки, Redis, logging, middleware, ошибки
    db/                BaseEntity, engine, session factory, Unit of Work
    models/            ORM-сущности
    repositories/      доступ к данным
    schemas/           Pydantic DTO и общий API response
    services/          сценарии приложения
    workers/           Celery app и задачи
  tests/               инфраструктурные тесты
docker-compose.yml     локальная инфраструктура
ARCHITECTURE.md        архитектурные решения
```

Настройки читаются Pydantic Settings из `.env`. Секреты нельзя коммитить;
версионируется только `.env.example`.
