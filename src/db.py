from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from urllib.parse import quote_plus
from src.config import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME
import logging

logger = logging.getLogger(__name__)


def get_db_engine() -> Engine:
    try:
        encoded_pass = quote_plus(DB_PASSWORD)
        db_url = f"postgresql+psycopg://{DB_USER}:{encoded_pass}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        engine = create_engine(db_url)

        with engine.connect() as conn:
            pass
        return engine
    except Exception as e:
        logger.critical(f"Failed to connect to database: {e}")
        raise