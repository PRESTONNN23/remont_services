## ВНИМАНИЕ 
## Проект навайбкоден, в PROMTS.md - пошаговые промпты

## Проект предназначен как небольшое веб-приложение для приёма и обработки заявок в ремонтную службу. Имеет БД и миграции, серию автотестов(tests/), роли. Запускается локально
## Запуск проекта

1. Собрать и запустить Docker Compose:

```bash
docker compose down --volumes --remove-orphans
docker compose build
docker compose up


Перейти в браузере:

Форма создания заявки: http://localhost:8000

Панель диспетчера: http://localhost:8000/dispatcher

Панель мастера (id=2): http://localhost:8000/master/2

Тестовые пользователи:
Диспетчер: id=1
Мастера: id=2, id=3

Проверка гонки
# Терминал 1
curl -X POST "http://localhost:8000/take/1/2"

# Терминал 2
curl -X POST "http://localhost:8000/take/1/3"
# Второй должен получить 409 Conflict

Автотесты
pytest tests/