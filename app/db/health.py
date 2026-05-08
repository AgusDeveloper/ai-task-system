from redis import Redis
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings


def check_postgres() -> str:
    try:
        engine = create_engine(settings.database_url, pool_pre_ping=True)
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return "ok"
    except SQLAlchemyError:
        return "unavailable"


def check_redis() -> str:
    try:
        client = Redis.from_url(settings.redis_url)
        client.ping()
        return "ok"
    except Exception:
        return "unavailable"

