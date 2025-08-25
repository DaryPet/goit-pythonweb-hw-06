from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from settings import DATABASE_URL
from logger_config import get_logger

logger = get_logger(__name__)

Base = declarative_base()

engine = create_async_engine(DATABASE_URL, echo=False, future=True)
logger.info("Async  SQLAlchemy engine создан для %s", DATABASE_URL)

SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Async Session for DB"""
    async with SessionLocal() as session:
        yield session
