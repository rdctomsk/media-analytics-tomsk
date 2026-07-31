# Архитектура Media Analytics Tomsk

## Clean Architecture

Backend разделён на HTTP, application и infrastructure слои. API отвечает за
валидацию и HTTP-контракт, сервисы — за сценарии, репозитории — за операции
хранения. FastAPI и SQLAlchemy не должны проникать в будущую предметную логику.
Зависимости направлены от внешних адаптеров к прикладному слою.

Все I/O операции API, PostgreSQL и Redis асинхронны. Идентификаторы сущностей —
UUID. `BaseEntity` задаёт `id`, `created_at` и `updated_at`; даты timezone-aware
и хранятся в UTC.

## Repository Pattern

`BaseRepository` инкапсулирует SQLAlchemy statements и предоставляет `create`,
`get`, `get_by_id`, `update`, `delete`, `exists`, `paginate`. Специализированные
репозитории расширяют его запросами конкретной сущности. Репозиторий делает
`flush`, но не определяет границу транзакции.

## Service Layer

`BaseService` получает репозиторий и реализует общие сценарии. Сервисы переводят
ошибки отсутствия и конфликта в прикладные исключения. HTTP-слой не формирует SQL
и не управляет ORM напрямую.

## Unit of Work

`UnitOfWork` — async context manager и граница транзакции. Он создаёт одну
`AsyncSession`, выполняет commit при успехе, rollback при исключении и всегда
закрывает сессию. Несколько репозиториев одного сценария должны использовать
сессию одного UoW.

## Redis

Единый async-клиент создаётся из `REDIS_URL`. `check_redis_connection` выполняет
PING, health API использует эту проверку, а lifespan закрывает connection pool.
Celery использует отдельные Redis databases для broker и result backend.

## Celery

`celery_app` включает UTC, JSON serialization и autodiscovery задач.
`celery-worker` выполняет задачи, `celery-beat` публикует периодическую ping
задачу. Ping служит инфраструктурной smoke-проверкой и пишет результат в log.

## Docker

Compose содержит пять сервисов:

- PostgreSQL 16 с `pg_isready`;
- Redis с `redis-cli ping`;
- backend с миграциями Alembic и HTTP healthcheck;
- Celery worker с `inspect ping`;
- Celery beat с проверкой PID.

Worker, beat и backend используют один image и один `.env`. `depends_on` ждёт
готовности PostgreSQL и Redis.

## Жизненный цикл HTTP-запроса

```text
HTTP request
  -> RequestContextMiddleware (request ID, timer)
  -> FastAPI routing and Pydantic validation
  -> Depends / AsyncSession
  -> Service
  -> Repository
  -> SQLAlchemy AsyncSession
  -> PostgreSQL
  -> unified ApiResponse
  -> access log and timing headers
```

Middleware принимает или создаёт `X-Request-ID`, измеряет время и возвращает
`X-Request-ID` и `X-Process-Time`. Обработчики исключений унифицируют ответы 400,
401, 403, 404, 409, 422 и 500 в поля `success`, `message`, `data`, `errors`.

## Конфигурация и logging

Pydantic Settings читает `APP_NAME`, `APP_ENV`, `DEBUG`, `SECRET_KEY`,
`DATABASE_URL`, `REDIS_URL`, `CELERY_BROKER_URL`, `CELERY_RESULT_BACKEND` и
`LOG_LEVEL` из `.env`. Logging выводится в stdout и поддерживает DEBUG, INFO,
WARNING и ERROR. Секреты не должны попадать в логи.

## Расширение

Новые сущности наследуют `BaseEntity`; новый сценарий получает отдельный service
и специализированный repository. Долгие операции оформляются идемпотентными
Celery-задачами. Пользователи, авторизация, источники данных, аналитика и AI
добавляются последующими этапами без изменения инфраструктурных контрактов.
