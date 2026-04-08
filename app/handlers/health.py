from app.handlers.base import BaseHandler


class HealthHandler(BaseHandler):
    """Проверка живости процесса."""
    async def get(self) -> None:
        """
        Возвращает статус ok.

        Notes:
            Не обращается к БД, удобно для probe.
        """
        await self.finish_json({"status": "ok"})
