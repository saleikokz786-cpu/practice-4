# Практика 4. Docker: Dockerfile и docker-compose

Файлы: `app/Dockerfile`, `docker-compose.yml`, `.env.example`.

## Что реализовано
- **Dockerfile**: `FROM` (python:3.12-slim), `WORKDIR`, `COPY requirements.txt` до кода (кэш слоёв), `RUN pip install --no-cache-dir`, `ENV`, `EXPOSE`, `HEALTHCHECK`, `CMD` (gunicorn).
- **docker-compose.yml**: сервисы `app` (build) и `db` (image postgres:16), `ports`, `environment` из `.env`, `volumes` (данные БД + init.sql), `depends_on` с `condition: service_healthy`, пользовательская сеть `app_net`, `healthcheck` для БД.

## Запуск
```bash
cp .env.example .env        # задать пароли
docker compose config -q    # валидация
docker compose up -d --build
docker compose ps
curl http://localhost:8080/health
curl http://localhost:8080/api/items
docker compose down         # данные сохраняются в томе db_data
```
## Вопросы к защите
- Разница `CMD`/`ENTRYPOINT`, `COPY`/`ADD`.
- Почему `requirements.txt` копируется отдельно (кэш слоёв).
- Почему `depends_on` без `condition` не ждёт готовности БД.
- Зачем именованный том.
