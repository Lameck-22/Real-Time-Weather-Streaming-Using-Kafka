from kafka import KafkaProducer
import time
import json
from weather_extract import extract_weather

city_names = ["Nairobi", "Kisumu", "Mombasa", "Nakuru", "Eldoret"]


producer = KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v:json.dumps(v).encode('utf-8')
)

topic = "weather_topic"

while True:
    for city in city_names:
            data = extract_weather(city)
            print(f"Sending weather data for {city} : {data}")
            producer.send(topic, value=data)
            time.sleep(5)




