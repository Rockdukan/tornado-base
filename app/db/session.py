from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine

from app.db.base import Base
from config.settings import get_settings

engine: AsyncEngine | None = None
session_factory: async_sessionmaker[AsyncSession] | None = None


async def init_engine() -> None:
    """Создаёт async-движок и при `DEBUG` — таблицы через `create_all`."""
    global engine, session_factory

    import app.models  # noqa: F401

    settings = get_settings()
    engine = create_async_engine(settings.DATABASE_URL, echo=settings.DEBUG)
    session_factory = async_sessionmaker(engine, expire_on_commit=False, autoflush=False)

    if settings.DEBUG:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)



async def close_engine() -> None:
    """Закрывает пул соединений."""
    global engine, session_factory

    if engine is not None:
        await engine.dispose()

    engine = None
    session_factory = None


@asynccontextmanager
async def session_scope() -> AsyncIterator[AsyncSession]:
    """
    Контекст асинхронной сессии с коммитом при успехе.

    Yields:
        Сессия БД.

    Raises:
        RuntimeError: Если фабрика сессий не инициализирована.
    """
    if session_factory is None:
        raise RuntimeError("session_factory не инициализирован.")

    async with session_factory() as session:

        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
