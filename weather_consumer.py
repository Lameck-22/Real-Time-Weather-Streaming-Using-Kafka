from kafka import KafkaConsumer
import json
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

consumer = KafkaConsumer(
    "weather_topic",
    bootstrap_servers="localhost:9092",
    group_id="weather-postgres-loader",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True
)

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(100),
    temperature NUMERIC(5, 2),
    wind_speed NUMERIC(5, 2),
    visibility INTEGER,
    description VARCHAR(255),
    recorded_at TIMESTAMP
);
"""

# 6 columns -> 6 %s placeholders
insert_query = """
    INSERT INTO weather_data (recorded_at, city, temperature, wind_speed, visibility, description)
    VALUES (%s, %s, %s, %s, %s, %s);
"""

conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()

cursor.execute(CREATE_TABLE_SQL)
conn.commit()

print("Listening for weather messages and loading to PostgreSQL...")

try:
    for msg in consumer:
        weather = msg.value
        print(f"Received weather: {weather}")

        if not isinstance(weather, dict):
            continue

        # Matched to your exact payload keys
        timestamp = weather.get("timestamp")
        city = weather.get("city")
        temp = weather.get("temperature")
        wind_speed = weather.get("wind_speed")
        visibility = weather.get("visibility")
        description = weather.get("description")

        cursor.execute(insert_query, (timestamp, city, temp, wind_speed, visibility, description))
        conn.commit()
        print(f"Inserted record for {city} at {timestamp}")

except KeyboardInterrupt:
    print("Stopping consumer...")
finally:
    cursor.close()
    conn.close()
    consumer.close()


