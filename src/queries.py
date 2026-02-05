from sqlalchemy import text

CREATE_LOCATIONS_TABLE = text("""
    CREATE TABLE IF NOT EXISTS locations (
        id SERIAL PRIMARY KEY,
        city_name VARCHAR(100) UNIQUE NOT NULL,
        latitude DECIMAL(10, 4),
        longitude DECIMAL(10, 4)
    );
""")

CREATE_FACTS_TABLE = text("""
    CREATE TABLE IF NOT EXISTS weather_facts (
        id SERIAL PRIMARY KEY,
        location_id INTEGER REFERENCES locations(id),
        temperature DECIMAL(5, 2),
        windspeed DECIMAL(5, 2),
        observation_time TIMESTAMP,
        ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
""")

INSERT_LOCATION = text("""
    INSERT INTO locations (city_name, latitude, longitude)
    VALUES (:name, :lat, :lon)
    ON CONFLICT (city_name) DO NOTHING;
""")

SELECT_ALL_CITIES = text("SELECT id, city_name, latitude, longitude FROM locations")