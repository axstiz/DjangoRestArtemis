# SPEC.md - Django REST Task Tracker

## 1. Project Overview

- **Project Name**: AlphaSoft Task Tracker
- **Type**: REST API на Django REST Framework
- **Core Functionality**: Система управления задачами для команды разработки с проектами, задачами, приоритетами и правами доступа
- **Target Users**: Сотрудники компании «Альфа-Софт» (техлиды, разработчики, PM)

## 2. Tech Stack

- Python 3.13+
- Django 5.x
- Django REST Framework 3.x
- drf-yasg (Swagger/Redoc)
- django-filter

## 3. Data Models

### 3.1 User (встроенная модель Django AbstractUser)

- username, email, password
- first_name, last_name

### 3.2 Project

| Поле | Тип | Описание |
|------|-----|----------|
| name | CharField(100) | Название проекта |
| description | TextField | Описание |
| owner | ForeignKey(User) | Создатель проекта |
| members | ManyToManyField(User) | Участники проекта |
| created_at | DateTimeField | Дата создания |
| updated_at | DateTimeField | Дата обновления |

### 3.3 Task

| Поле | Тип | Описание |
|------|-----|----------|
| project | ForeignKey(Project) | Проект |
| title | CharField(200) | Заголовок задачи |
| description | TextField | Описание |
| priority | CharField | low, medium, high, urgent |
| status | CharField | todo, in_progress, review, done |
| deadline | DateField | Дедлайн |
| author | ForeignKey(User) | Автор задачи |
| assignee | ForeignKey(User) | Исполнитель |
| created_at | DateTimeField | Дата создания |
| updated_at | DateTimeField | Дата обновления |

## 4. API Endpoints

### 4.1 Authentication

- `POST /api/auth/register/` - Регистрация пользователя
- `POST /api/auth/login/` - Получение токена
- `POST /api/auth/logout/` - Удаление токена
- `GET /api/auth/me/` - Текущий пользователь

### 4.2 Projects

- `GET /api/projects/` - Список проектов пользователя
- `POST /api/projects/` - Создать проект
- `GET /api/projects/{id}/` - Детали проекта
- `PUT /api/projects/{id}/` - Обновить проект
- `DELETE /api/projects/{id}/` - Удалить проект
- `POST /api/projects/{id}/members/` - Добавить участника
- `DELETE /api/projects/{id}/members/{user_id}/` - Удалить участника

### 4.3 Tasks

- `GET /api/projects/{project_id}/tasks/` - Список задач проекта с фильтрами
- `POST /api/projects/{project_id}/tasks/` - Создать задачу
- `GET /api/tasks/{id}/` - Детали задачи
- `PUT /api/tasks/{id}/` - Обновить задачу
- `DELETE /api/tasks/{id}/` - Удалить задачу
- `PATCH /api/tasks/{id}/status/` - Изменить статус/приоритет

## 5. Permissions

| Роль | Права |
|------|-------|
| Владелец проекта | Полный доступ: управление участниками, редактирование/удаление любых задач |
| Исполнитель | Изменение статуса и приоритета задачи |
| Автор (не владелец) | Редактирование описания, удаление своей задачи |
| Участник проекта | Просмотр задач проекта, создание задач |
| Не участник | Нет доступа к проекту и его задач��м |

## 6. Filtering & Pagination

- **Фильтрация задач**: project, status, priority, assignee, deadline (gte, lte)
- **Пагинация**: 20 объектов на странице
- **Search**: title (icontains)

## 7. Documentation

- Swagger UI: `/swagger/`
- ReDoc: `/redoc/`

## 8. Acceptance Criteria

1. ✅ Пользователь может зарегистрироваться и получить токен
2. ✅ Пользователь может создать проект и добавить участников
3. ✅ Только участники проекта видят его задачи
4. ✅ Задачи поддерживают все поля: title, description, priority, status, deadline
5. ✅ Фильтрация работает по всем параметрам
6. ✅ Права доступа реализованы согласно таблице выше
7. ✅ Документация Swagger/Redoc доступна
8. ✅ Код соответствует PEP8