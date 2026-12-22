import os
import requests
from dotenv import load_dotenv
import json
import time
from datetime import datetime, timezone, timedelta

load_dotenv()  # Load variables from .env file

API_KEY = os.getenv("API_KEY")
city_names = ["Nairobi", "Kisumu", "Mombasa", "Nakuru", "Eldoret"]



def extract_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    raw_weather = response.json()

    #print(json.dumps(raw_weather, indent=2))

    extracted_weather = {
        "timestamp": datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M:%S"),
        "city" : raw_weather.get("name"),
        "temperature" : raw_weather["main"]["temp"],
        "wind_speed" : raw_weather["wind"]["speed"],
        "visibility" : raw_weather["visibility"],
        "description" : raw_weather["weather"][0]["description"]
    }

    return extracted_weather

if __name__ == '__main__':
    for city in city_names:
        data = extract_weather(city)
        print(data)



        