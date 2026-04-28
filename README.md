# HW11 — Contacts REST API з аутентифікацією

## Функціонал

- ✅ Реєстрація та вхід користувача
- ✅ JWT авторизація (access token)
- ✅ Верифікація email
- ✅ Кожен користувач має доступ лише до своїх контактів
- ✅ Rate limiting для `/users/me` (5 запитів/хвилину)
- ✅ CORS увімкнено
- ✅ Оновлення аватара через Cloudinary

## Запуск

1. Скопіюйте `.env.example` → `.env` та заповніть змінні:
```bash
cp .env.example .env
```

2. Запустіть через Docker Compose:
```bash
docker-compose up --build
```

3. Документація API: http://localhost:8000/docs

## API Endpoints

### Auth
| Метод | URL | Опис |
|-------|-----|------|
| POST | `/auth/register` | Реєстрація |
| POST | `/auth/login` | Вхід (JWT) |
| GET | `/auth/verify-email?token=...` | Верифікація email |

### Users
| Метод | URL | Опис |
|-------|-----|------|
| GET | `/users/me` | Профіль (rate limited) |
| PATCH | `/users/me/avatar` | Оновити аватар |

### Contacts
| Метод | URL | Опис |
|-------|-----|------|
| GET | `/contacts/` | Всі контакти |
| POST | `/contacts/` | Створити контакт |
| GET | `/contacts/{id}` | Отримати контакт |
| PUT | `/contacts/{id}` | Оновити контакт |
| DELETE | `/contacts/{id}` | Видалити контакт |
| GET | `/contacts/birthdays` | Дні народження (7 днів) |

## Налаштування .env

```env
DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/contacts_db
SECRET_KEY=your_super_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

MAIL_USERNAME=your@gmail.com
MAIL_PASSWORD=your_app_password
MAIL_FROM=your@gmail.com
MAIL_PORT=465
MAIL_SERVER=smtp.gmail.com

CLOUDINARY_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
```
