from tornado.web import Application

from app.handlers.api.v1.user import UserListHandler
from app.handlers.auth import LoginHandler
from app.handlers.health import HealthHandler
from app.websocket.chat import ChatSocketHandler
from config.settings import Settings


def make_app(settings: Settings) -> Application:
    """
    Собирает маршруты Tornado-приложения.

    Args:
        settings: Конфигурация процесса.

    Returns:
        Экземпляр `Application`.
    """
    return Application(
        [
            (r"/healthz", HealthHandler),
            (r"/api/v1/users", UserListHandler),
            (r"/auth/login", LoginHandler),
            (r"/ws/chat", ChatSocketHandler),
        ],
        debug=settings.DEBUG,
    )
