import logging

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

from config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

engine = create_async_engine(
    settings.database_url,
    echo=False,
    pool_size=20,
    max_overflow=10,
    pool_pre_ping=True,
)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session


async def init_db():
    from sqlalchemy import inspect as sa_inspect

    async with engine.begin() as conn:
        def _create_tables(sync_conn):
            inspector = sa_inspect(sync_conn)
            existing = set(inspector.get_table_names())
            for table in Base.metadata.sorted_tables:
                if table.name not in existing:
                    logger.info(f"[db] Creando tabla: {table.name}")
                    table.create(sync_conn)
                else:
                    logger.info(f"[db] Tabla ya existe: {table.name}")

        await conn.run_sync(_create_tables)
    logger.info("[db] Tablas verificadas/creadas correctamente.")
