from src.extract import extract_weather_data, save_weather_data
from src.transform import (
    load_weather_data,
    transform_weather_data,
    save_transformed_data
)
from src.load import (
    load_transformed_data,
    connect_to_database,
    create_weather_table,
    insert_weather_data
)


def run_pipeline():
    print("Starting Python Data Extraction Pipeline...")

    # Extraction
    weather_data = extract_weather_data()
    save_weather_data(weather_data)

    # Transformation
    raw_data = load_weather_data()
    transformed_data = transform_weather_data(raw_data)
    save_transformed_data(transformed_data)

    # Loading
    data = load_transformed_data()
    connection = connect_to_database()

    try:
        create_weather_table(connection)
        insert_weather_data(connection, data)
    finally:
        connection.close()

    print("Python Data Extraction Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()