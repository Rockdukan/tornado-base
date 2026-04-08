from tornado.websocket import WebSocketHandler


class ChatSocketHandler(WebSocketHandler):
    """Минимальный эхо-сокет для демонстрации."""
    def open(self) -> None:
        self.write_message("connected")

    def on_message(self, message: str | bytes) -> None:
        if isinstance(message, bytes):
            text = message.decode("utf-8", errors="replace")
        else:
            text = message

        self.write_message(f"echo: {text}")
