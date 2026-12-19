import json
from pathlib import Path
import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()

def load_transformed_data():
    file_path = Path(__file__).resolve().parent.parent / "data" / "transformed_weather.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)
def connect_to_database():
    connection = psycopg2.connect(
        host="localhost",
        database="python_data_pipeline",
        user="postgres",
        password=os.getenv("DB_PASSWORD"),
        port="5432"
    )

    return connection
def create_weather_table(connection):
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            id SERIAL PRIMARY KEY,
            temperature FLOAT,
            humidity INTEGER,
            wind_speed FLOAT,
            timestamp TIMESTAMP
        );
    """)

    connection.commit()
    cursor.close()
def insert_weather_data(connection, data):
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO weather (
            temperature,
            humidity,
            wind_speed,
            timestamp
        )
        VALUES (%s, %s, %s, %s)
         ON CONFLICT (timestamp) DO NOTHING
        """, 
    (
        data["temperature"],
        data["humidity"],
        data["wind_speed"],
        data["timestamp"]
    ))

    connection.commit()
    cursor.close()

if __name__ == "__main__":
    connection = None

    try:
        data = load_transformed_data()
        connection = connect_to_database()

        create_weather_table(connection)
        insert_weather_data(connection, data)

        print("Weather data successfully loaded into PostgreSQL!")
    except Exception as error:
        print(f"An error occured: {error}")

    finally:
        if connection is not None:
            connection.close()
