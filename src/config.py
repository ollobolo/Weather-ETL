import os
import logging
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
env_path = os.path.join(basedir, '.env')

if os.path.exists(env_path):
    load_dotenv(env_path)
else:
    logging.warning(f"Configuration file not found at: {env_path}")

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
    raise ValueError("Missing database credentials in .env file.")

INITIAL_CITIES = [
    {"name": "Warszawa", "lat": 52.2297, "lon": 21.0122},
    {"name": "Krakow", "lat": 50.0647, "lon": 19.9450},
    {"name": "Gdansk", "lat": 54.3520, "lon": 18.6466},
    {"name": "Wroclaw", "lat": 51.1079, "lon": 17.0385},
    {"name": "Poznan", "lat": 52.4064, "lon": 16.9252},
]