# AlphaSoft Task Tracker

REST API система управления задачами для компании «Альфа-Софт», построенная на Django REST Framework.

## Функциональность

- **Пользователи и проекты**: Регистрация, создание проектов, управление участниками
- **Задачи**: Создание, редактирование, удаление задач с приоритетами и статусами
- **Права доступа**: Разделение прав между владельцем, участниками и авторами задач
- **Фильтрация**: Фильтрация задач по проекту, статусу, приоритету, исполнителю, дате дедлайна
- **Документация**: Swagger UI и ReDoc

## Требования

- Python 3.13+
- Django 6.0+
- Django REST Framework 3.15+
- django-filter
- drf-yasg
- djoser

## Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd DjangoRestArtemis
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Настройте переменные окружения:
```bash
export DJANGO_SETTINGS_MODULE=alphasoft.settings
```

4. Примените миграции:
```bash
python -m django migrate
```

5. Запустите сервер:
```bash
python -m django runserver
```

## API Endpoints

### Аутентификация

- `POST /api/auth/register/` - Регистрация пользователя
- `POST /api/auth/login/` - Вход (получение токена)
- `GET /api/auth/me/` - Текущий пользователь

### Проекты

- `GET /api/projects/` - Список проектов
- `POST /api/projects/` - Создать проект
- `GET /api/projects/{id}/` - Детали проекта
- `PUT /api/projects/{id}/` - Обновить проект
- `DELETE /api/projects/{id}/` - Удалить проект
- `POST /api/projects/{id}/add_member/` - Добавить участника
- `DELETE /api/projects/{id}/remove_member/{user_id}/` - Удалить участника

### Задачи

- `GET /api/projects/{project_id}/tasks/` - Список задач
- `POST /api/projects/{project_id}/tasks/` - Создать задачу
- `GET /api/projects/{project_id}/tasks/{id}/` - Детали задачи
- `PUT /api/projects/{project_id}/tasks/{id}/` - Обновить задачу
- `DELETE /api/projects/{project_id}/tasks/{id}/` - Удалить задачу
- `PATCH /api/projects/{project_id}/tasks/{id}/update_status/` - Изменить статус/приоритет

### Фильтрация задач

- `?status=todo|in_progress|review|done`
- `?priority=low|medium|high|urgent`
- `?assignee=<user_id>`
- `?deadline_gte=<date>`
- `?deadline_lte=<date>`

## Документация

- Swagger UI: http://localhost:8000/swagger/
- ReDoc: http://localhost:8000/redoc/

## Права доступа

| Роль | Права |
|------|-------|
| Владелец проекта | Полный доступ к проекту и задачам |
| Участник проекта | Просмотр и создание задач |
| Исполнитель | Изменение статуса и приоритета |
| Автор задачи | Редактирование описания, удаление задачи |

## Стек

- Django 6.0
- Django REST Framework 3.15
- SQLite
- drf-yasg (документация)
- django-filter (фильтрация)