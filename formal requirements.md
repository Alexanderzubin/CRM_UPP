# User cases:
1) я, как пользователь могу:
    * зарегистрироваться путем ввода электронной почты и пользовательского пароля;
    * ввести в поля электронную почту и пароль для авторизации;
    * нажать на кнопку "запомнить меня" в целях непрерывности сессии при закрытии вкладки с сервисом в браузере;
    * нажать на кнопку "забыл пароль" и получить код для восстановления пароля на электронную почту, введенную при регистрации;
    * внести новый договор путем заполнения предложенных полей;
    * загрузить договор в формате PDF;
    * открыть реестр договоров с возможностью скроллинга или пагинации страницы;
    * осуществлять поиска договоров через окно поиска с фильтрами по дате/ФИО(наименование) клиента;
    * перейти в карточку договора при нажатии на номер договора в реестре;
    * редактрировать данные договора в карточке;
    * скачивать скан договора при нажатии на кнопку "скачать";
    * получать аналитику в виде круговой или линейного графика;
    * получать уведомления о дате оплаты договора на электронную почту;

# Технологический стек
#### Бэк
1) FastAPI 
2) SQLAlchemy 2.0 — ORM + Alembic
3) PostgreSQL 
4) Pydantic
5) Authlib / PyJWT
6) Passlib (bcrypt)
7) Celery + Redis
8) Email (SMTP)
9) Matplotlib/Plotly/Pandas
10) MinIO/S3/локальное хранилище

#### Фронт  
React + TypeScript или Vue 3  
TailwindCSS  
Axios

#### Инфраструктура  
Docker + docker-compose

## Примерная структура проекта:
```
crm_app/
│
├── alembic/                     # миграции БД
├── alembic.ini
│
├── app/
│   ├── config.py                # конфигурация, env переменные
│   ├── main.py                  # точка входа FastAPI
│   ├── dependencies.py          # зависимости: current_user, pagination и др.
│   │
│   ├── database/
│   │   ├── session.py           # подключение к БД
│   │   └── base.py              # Base = declarative_base()
│   │
│   ├── models/                  # SQLAlchemy модели
│   │   ├── user.py
│   │   ├── contract.py
│   │   └── notifications.py
│   │
│   ├── schemas/                 # Pydantic-схемы
│   │   ├── user.py
│   │   ├── auth.py
│   │   ├── contract.py
│   │   └── analytics.py
│   │
│   ├── routers/                 # маршруты FastAPI
│   │   ├── auth.py              # регистрация, логин, "забыли пароль"
│   │   ├── users.py
│   │   ├── contracts.py
│   │   ├── analytics.py
│   │   └── files.py             # загрузка/скачивание PDF
│   │
│   ├── services/                # бизнес-логика
│   │   ├── auth_service.py      # JWT, refresh tokens, remember-me
│   │   ├── user_service.py
│   │   ├── contract_service.py
│   │   ├── analytics_service.py
│   │   ├── notification_service.py
│   │   └── email_service.py
│   │
│   ├── utils/
│   │   ├── hashing.py           # bcrypt-пароли
│   │   ├── jwt.py               # токены
│   │   └── file_storage.py      # работа с PDF (S3/MinIO/локально)
│   │
│   ├── workers/                 # фоновые задачи Celery (если используется)
│   │   ├── celery_app.py
│   │   └── tasks.py             # регулярные уведомления
│   │
│   └── static/                  # статические файлы (если нужно)
│
├── tests/                       # pytest тесты
│
├── .env                         # переменные окружения
├── docker-compose.yml
├── Dockerfile
└── README.md
```