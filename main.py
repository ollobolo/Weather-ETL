import time
import logging
from src.db import get_db_engine
from src.etl import get_http_session, init_db_schema, get_cities, extract_weather, transform_and_load

logger = logging.getLogger(__name__)

def main():
    logger.info("Starting ETL process...")

    engine = get_db_engine()
    session = get_http_session()
    init_db_schema(engine)

    cities = get_cities(engine)
    logger.info(f"Found {len(cities)} cities to process.")

    success_count = 0
    for city in cities:
        data = extract_weather(session, city['lat'], city['lon'])
        if data:
            transform_and_load(engine, city['id'], city['name'], data)
            success_count += 1
        time.sleep(0.2)

    logger.info(f"Job finished. Processed {success_count}/{len(cities)} records.")


if __name__ == "__main__":
    main()