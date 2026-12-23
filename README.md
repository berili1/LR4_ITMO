# ЛР №4 — мандатная модель доступа (вариант 1)

Участники: **Орлов К. П.** — backend, БД, модель доступа; **Мухтаров А. К.** — frontend, тесты, документация.

## Запуск
1. Установите Docker и Docker Compose.
2. Создайте `.env` из `.env.example` (`cp .env.example .env`; PowerShell: `Copy-Item .env.example .env`).
3. Выполните `docker compose up --build`.
4. Откройте http://localhost:5173. API: http://localhost:8000/docs.

При запуске создаются таблицы PostgreSQL и демонстрационные ресурсы. Миграция Alembic также включена в `backend/alembic`.

## Реализация
- React + Vite + TypeScript; FastAPI; PostgreSQL; SQLAlchemy; Alembic; Docker Compose.
- `POST /api/register`: регистрация, валидация логина и пароля, уникальный логин, Argon2id.
- `GET /api/resources?login=...`: список ресурсов и решение о доступе.
- `GET /api/resources/{id}?login=...`: выдача содержимого только при разрешённом доступе.
- Логирование событий без паролей; pytest-тесты регистрации и модели доступа.

## Уровни и правило
`public=0`, `internal=1`, `confidential=2`, `secret=3`. Доступ разрешён, если уровень допуска пользователя не ниже классификации ресурса: `clearance >= classification`. Новый пользователь получает `internal`. Это учебное назначение; в реальной системе изменение допуска должно быть административной операцией.

## API-примеры
Регистрация:
```bash
curl -X POST http://localhost:8000/api/register -H "Content-Type: application/json" -d '{"login":"student_01","password":"StrongPass1!"}'
```
Список:
```bash
curl "http://localhost:8000/api/resources?login=student_01"
```
Открытие ресурса:
```bash
curl "http://localhost:8000/api/resources/1?login=student_01"
```
Коды: `201` — создано; `409` — логин занят; `422` — ошибка валидации; `403` — недостаточный допуск; `404` — пользователь/ресурс не найден.

## Тесты
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```
Тесты используют SQLite in-memory, PostgreSQL для запуска приложения не требуется.

## Безопасность
Argon2id с индивидуальной солью и параметрами из окружения; пароль не хранится в открытом виде и не попадает в логи; уникальность логина обеспечивается БД; проверка мандатного доступа выполняется backend. `.env` исключён из Git, в репозитории только `.env.example`.

**Важно:** `login` в query-параметрах — демонстрационный способ выбрать пользователя для лабораторной проверки, а не полноценная аутентификация. В реальной системе требуется сессия или токен, а пользователь должен определяться по проверенному контексту авторизации.

## GitHub
Создайте пустой репозиторий `LR4-Mandatory-Access-Control`, распакуйте архив и загрузите содержимое корневой папки. Не публикуйте настоящий `.env`, пароли и секреты.
