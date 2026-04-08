import json
from typing import Any

from tornado.web import RequestHandler


class BaseHandler(RequestHandler):
    """Базовый обработчик с JSON-ответами."""
    def set_default_headers(self) -> None:
        self.set_header("Content-Type", "application/json; charset=UTF-8")

    async def finish_json(self, payload: dict[str, Any]) -> None:
        """
        Сериализует объект в JSON и завершает запрос.

        Args:
            payload: Данные ответа.
        """
        await self.finish(json.dumps(payload, ensure_ascii=False))
