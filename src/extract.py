import requests
import json
from pathlib import Path
API_URL = "https://api.open-meteo.com/v1/forecast"
PARAMS = {
    "latitude": -25.7479,
    "longitude":28.2293,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
}
def extract_weather_data():
    response = requests.get(API_URL, params=PARAMS)
    response.raise_for_status()
    return response.json()
def save_weather_data(data):
    file_path = Path(__file__).resolve().parent.parent / "data" / "weather_data.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data,file,indent=4)

if __name__ == "__main__":
    weather_data = extract_weather_data()
    save_weather_data(weather_data)
    print("Weather data saved successfully!")

