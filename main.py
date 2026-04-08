import asyncio

import tornado.ioloop
from tornado.ioloop import IOLoop, PeriodicCallback

from app.application import make_app
from app.db.session import init_engine
from app.tasks.cleanup import noop_tick
from config.settings import get_settings


def main() -> None:
    """
    Инициализирует БД в asyncio-цикле, поднимает HTTP и периодический callback.

    Notes:
        Остановка по Ctrl+C завершает процесс без явного `close_engine` в этом скелете.
    """
    asyncio.run(init_engine())
    settings = get_settings()
    application = make_app(settings)
    application.listen(settings.PORT, settings.HOST)
    PeriodicCallback(noop_tick, 60_000).start()
    IOLoop.current().start()



if __name__ == "__main__":
    main()
