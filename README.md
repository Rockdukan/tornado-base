# Tornado Base — базовый шаблон для приложений на Tornado
Tornado — это асинхронный сетевой фреймворк и веб-сервер для Python.
Он хорошо подходит для приложений с WebSocket и длительными соединениями.
![screenshot](screenshot.jpg)

## 🔧 В шаблоне реализовано:
- Базовая структура проекта
- Конфигурация через `config/` и файл `.env`
- Асинхронные обработчики, `Application` и точка входа `main.py`
- Доступ к БД через SQLAlchemy 2 async и `session_scope`
- WebSocket `echo` и периодический callback-заготовка

## 📦 Структура проекта
```
├── app/
│   ├── handlers/
│   ├── db/
│   ├── models/
│   ├── websocket/
│   ├── tasks/
│   ├── middlewares/
│   └── application.py
├── config/
├── tests/
├── main.py
├── env.example
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## ⚙️ Установка и запуск
#### uv
```bash
git clone https://gitverse.ru/Rockdukan/tornado-base.git
cd tornado-base
uv venv
uv sync
uv run python main.py
```

#### venv
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python main.py
```

## 🧪 Тестирование
```bash
uv sync --extra dev
uv run pytest -q
```

## 🌐 Маршруты

- `GET /healthz`
  Простой health-check эндпоинт. Возвращает JSON:

  ```json
  {"status": "ok"}
  ```

- `GET /api/v1/users`
  Возвращает JSON с количеством строк в таблице пользователей:

  ```json
  {"count": 0}
  ```

- `GET /auth/login`
  Заготовка ответа в JSON для экрана входа.

- `WS /ws/chat`
  Эхо входящих текстовых сообщений по WebSocket.
