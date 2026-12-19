import json
from pathlib import Path


def load_weather_data():
    file_path = Path(__file__).resolve().parent.parent / "data" / "weather_data.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def transform_weather_data(data):
    current_weather = data["current"]

    transformed_data = {
        "temperature": current_weather["temperature_2m"],
        "humidity": current_weather["relative_humidity_2m"],
        "wind_speed": current_weather["wind_speed_10m"],
        "timestamp": current_weather["time"]
    
    }
    return transformed_data


def save_transformed_data(data):
    file_path = Path(__file__).resolve().parent.parent / "data" / "transformed_weather.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

if __name__ == "__main__":
    weather_data = load_weather_data()
    transformed_data = transform_weather_data(weather_data)
    save_transformed_data(transformed_data)

    print("Transformed weather data saved successfully!")

    print(transformed_data)

   

