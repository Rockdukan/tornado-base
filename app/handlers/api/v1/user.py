from sqlalchemy import func, select

from app.db.session import session_scope
from app.handlers.base import BaseHandler
from app.models.user import User


class UserListHandler(BaseHandler):
    """Считает записи `User` в БД (0, если таблица пуста или не создана)."""
    async def get(self) -> None:
        """
        Возвращает количество пользователей.

        Notes:
            Ошибки соединения с БД приведут к ответу 500 от Tornado.

        Raises:
            RuntimeError: Если сессии не сконфигурированы.
        """
        async with session_scope() as session:
            total = await session.scalar(select(func.count(User.id)))

        await self.finish_json({"count": int(total or 0)})
