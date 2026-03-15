# Advertisement Service

Сервис объявлений о купле-продаже, реализованный на FastAPI.
Позволяет создавать, редактировать, удалять и искать объявления.

## Используемые технологии

* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker
* Pydantic

---

# Функциональность

Сервис поддерживает следующие операции:

| Метод  | Endpoint            | Описание                   |
| ------ | ------------------- | -------------------------- |
| POST   | /advertisement      | Создание объявления        |
| GET    | /advertisement/{id} | Получение объявления по id |
| PATCH  | /advertisement/{id} | Обновление объявления      |
| DELETE | /advertisement/{id} | Удаление объявления        |
| GET    | /advertisement      | Поиск объявлений           |

---

# Поля объявления

Каждое объявление содержит:

* **title** — заголовок
* **description** — описание
* **price** — цена
* **author** — автор объявления
* **created_at** — дата создания

---

# Структура проекта

```
advertisement_service
│
├── app
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── database.py
│
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

---

# Запуск проекта

## 1. Клонировать репозиторий

```
git clone <repo_url>
cd advertisement_service
```

## 2. Запустить сервис

```
docker compose up --build
```

После запуска сервис будет доступен по адресу:

```
http://localhost:8000
```

---

# Документация API

FastAPI автоматически генерирует Swagger документацию.

Открыть можно по адресу:

```
http://localhost:8000/docs
```

---

# Примеры запросов

## Создание объявления
```
POST /advertisement
```
```json
{
  "title": "iPhone 14",
  "description": "Новый телефон",
  "price": 900,
  "author": "Ivan"
}
```

---

## Получение объявления
```
GET /advertisement/1
```
---

## Обновление объявления
```
PATCH /advertisement/1
```
```json
{
  "price": 850
}
```

---

## Удаление объявления
```
DELETE /advertisement/1
```
---

## Поиск объявлений

По автору:

```
GET /advertisement?author=Ivan
```

По заголовку:

```
GET /advertisement?title=iphone
```

По цене:

```
GET /advertisement?price=900
```

---

# Подключение к базе данных

Параметры подключения PostgreSQL:

```
Host: localhost
Port: 5432
Database: advertisements
User: postgres
Password: postgres
```

Для просмотра базы данных можно использовать DBeaver.

