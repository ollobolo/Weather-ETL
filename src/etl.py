import time
import requests
import pandas as pd
import logging
from typing import List, Dict, Any, Optional
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from sqlalchemy.engine import Engine

from src import queries
from src.config import INITIAL_CITIES

logger = logging.getLogger(__name__)

def get_http_session() -> requests.Session:
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('https://', adapter)
    return session

def init_db_schema(engine: Engine):
    try:
        with engine.connect() as conn:
            conn.execute(queries.CREATE_LOCATIONS_TABLE)
            conn.execute(queries.CREATE_FACTS_TABLE)
            for city in INITIAL_CITIES:
                conn.execute(queries.INSERT_LOCATION, city)
            conn.commit()
        logger.info("Database schema initialized.")
    except Exception as e:
        logger.error(f"Schema initialization failed: {e}")
        raise

def get_cities(engine: Engine) -> List[Dict[str, Any]]:
    try:
        with engine.connect() as conn:
            result = conn.execute(queries.SELECT_ALL_CITIES)
            return [{"id": row[0], "name": row[1], "lat": row[2], "lon": row[3]} for row in result]
    except Exception as e:
        logger.error(f"Failed to fetch cities: {e}")
        raise

def extract_weather(session: requests.Session, lat: float, lon: float) -> Optional[Dict[str, Any]]:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon, "current_weather": "true"}
    try:
        response = session.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json().get("current_weather", {})
    except Exception as e:
        logger.warning(f"API request failed: {e}")
        return None

def transform_and_load(engine: Engine, city_id: int, city_name: str, raw_data: Dict[str, Any]):
    try:
        record = {
            "location_id": city_id,
            "temperature": raw_data.get("temperature"),
            "windspeed": raw_data.get("windspeed"),
            "observation_time": raw_data.get("time")
        }
        df = pd.DataFrame([record])
        df['observation_time'] = pd.to_datetime(df['observation_time'])
        df.to_sql('weather_facts', engine, if_exists='append', index=False)
        logger.info(f"Loaded data for {city_name}: {record['temperature']}C")
    except Exception as e:
        logger.error(f"Load failed for {city_name}: {e}")