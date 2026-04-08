from app.handlers.base import BaseHandler


class LoginHandler(BaseHandler):
    """Заготовка под форму входа (без реальной аутентификации)."""
    async def get(self) -> None:
        """
        Сообщает клиенту, что метод входа не реализован в скелете.

        Notes:
            Ответ сериализуется через `finish_json`.
        """
        await self.finish_json({"detail": "Реализуйте проверку учётных данных в сервисе auth."})
