import json
import src.transform as transform
from src.transform import (
    transform_weather_data,
    load_weather_data,
    save_transformed_data
)
from src.load import load_transformed_data
from src.load import connect_to_database
import main 

def test_transform_weather_data():
    sample_data = {
        "current": {
            "temperature_2m": 23.6,
            "relative_humidity_2m": 57,
            "wind_speed_10m": 6.8,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert result == {
        "temperature": 23.6,
        "humidity": 57,
        "wind_speed": 6.8,
        "timestamp": "2026-12-19T12:00"
    }

def test_transform_weather_data_with_zero_values():

    sample_data = {
        "current": {
            "temperature_2m": 0,
            "relative_humidity_2m": 0,
            "wind_speed_10m": 0,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["temperature"] == 0
    assert result["humidity"] == 0
    assert result["wind_speed"] == 0

def test_transform_weather_data_has_correct_keys():

    sample_data = {
        "current": {
            "temperature_2m": 20,
            "relative_humidity_2m": 60,
            "wind_speed_10m": 5,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert set(result.keys()) == {
        "temperature",
        "humidity",
        "wind_speed",
        "timestamp"
    }

def test_transform_weather_data_with_missing_current_key():

    sample_data = {}

    try:
        transform_weather_data(sample_data)
    except KeyError:
        pass
    else:
        assert False, "Expected a KeyError"

def test_transform_weather_data_with_missing_temperature():

    sample_data = {
        "current": {
            "relative_humidity_2m": 60,
            "wind_speed_10m": 5,
            "time": "2026-12-19T12:00"
        }
    }

    try:
        transform_weather_data(sample_data)
    except KeyError:
        pass
    else:
        assert False, "Expected a KeyError"

def test_transform_weather_data_with_missing_humidity():

    sample_data = {
        "current": {
            "temperature_2m": 20,
            "wind_speed_10m": 5,
            "time": "2026-12-19T12:00"
        }
    }

    try:
        transform_weather_data(sample_data)
    except KeyError:
        pass
    else:
        assert False, "Expected a KeyError" 

def test_transform_weather_data_with_missing_wind_speed():

    sample_data = {
        "current": {
            "temperature_2m": 20,
            "relative_humidity_2m": 60,
            "time": "2026-12-19T12:00"
        }
    }

    try:
        transform_weather_data(sample_data)
    except KeyError:
        pass
    else:
        assert False, "Expected a KeyError"

def test_transform_weather_data_with_missing_timestamp():

    sample_data = {
        "current": {
            "temperature_2m": 20,
            "relative_humidity_2m": 60,
            "wind_speed_10m": 5
        }
    }

    try:
        transform_weather_data(sample_data)
    except KeyError:
        pass
    else:
        assert False, "Expected a KeyError"

def test_transform_weather_data_with_negative_temperature():

    sample_data = {
        "current": {
            "temperature_2m": -5.5,
            "relative_humidity_2m": 70,
            "wind_speed_10m": 8,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["temperature"] == -5.5

def test_transform_weather_data_with_decimal_values():

    sample_data = {
        "current": {
            "temperature_2m": 18.75,
            "relative_humidity_2m": 65,
            "wind_speed_10m": 4.35,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["temperature"] == 18.75
    assert result["wind_speed"] == 4.35

def test_transform_weather_data_with_maximum_humidity():

    sample_data = {
        "current": {
            "temperature_2m": 25,
            "relative_humidity_2m": 100,
            "wind_speed_10m": 10,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["humidity"] == 100

def test_transform_weather_data_with_minimum_humidity():

    sample_data = {
        "current": {
            "temperature_2m": 25,
            "relative_humidity_2m": 0,
            "wind_speed_10m": 10,
            "time": "2026-12-19T12:00"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["humidity"] == 0

def test_transform_weather_data_preserves_timestamp():

    sample_data = {
        "current": {
            "temperature_2m": 22,
            "relative_humidity_2m": 55,
            "wind_speed_10m": 7,
            "time": "2026-12-19T15:30"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["timestamp"] == "2026-12-19T15:30"

def test_transform_weather_data_with_zero_wind_speed():

    sample_data = {
        "current": {
            "temperature_2m": 22,
            "relative_humidity_2m": 55,
            "wind_speed_10m": 0,
            "time": "2026-12-19T15:30"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["wind_speed"] == 0

def test_transform_weather_data_with_decimal_wind_speed():

    sample_data = {
        "current": {
            "temperature_2m": 22,
            "relative_humidity_2m": 55,
            "wind_speed_10m": 0.25,
            "time": "2026-12-19T15:30"
        }
    }

    result = transform_weather_data(sample_data)

    assert result["wind_speed"] == 0.25

def test_transform_weather_data_does_not_modify_original_data():

    sample_data = {
        "current": {
            "temperature_2m": 22,
            "relative_humidity_2m": 55,
            "wind_speed_10m": 7,
            "time": "2026-12-19T15:30"
        }
    }

    original_data = sample_data.copy()

    transform_weather_data(sample_data)

    assert sample_data == original_data

def test_load_weather_data():
    result = load_weather_data()

    assert isinstance(result, dict)
    assert "current" in result

def test_load_weather_data_contains_weather_fields():
    result = load_weather_data()

    assert "temperature_2m" in result["current"]
    assert "relative_humidity_2m" in result["current"]
    assert "wind_speed_10m" in result["current"]
    assert "time" in result["current"]

def test_save_transformed_data(tmp_path):

    sample_data = {
        "temperature": 22,
        "humidity": 55,
        "wind_speed": 7,
        "timestamp": "2026-12-19T15:30"
    }

    test_file = tmp_path / "data" / "transformed_weather.json"
    test_file.parent.mkdir()

    original_path = transform.Path

    transform.Path = lambda *args, **kwargs: test_file

    save_transformed_data(sample_data)

    with open(test_file, "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data == sample_data

    transform.Path = original_path

def test_load_transformed_data():
    result = load_transformed_data()

    assert isinstance(result, dict)
    assert "temperature" in result
    assert "humidity" in result
    assert "wind_speed" in result
    assert "timestamp" in result

def test_connect_to_database(monkeypatch):

    expected_connection = object()

    def mock_connect(**kwargs):
        assert kwargs["host"] == "localhost"
        assert kwargs["database"] == "python_data_pipeline"
        assert kwargs["user"] == "postgres"
        assert kwargs["port"] == "5432"

        return expected_connection

    monkeypatch.setattr("src.load.psycopg2.connect", mock_connect)

    result = connect_to_database()

    assert result is expected_connection

def test_create_weather_table():
    class MockCursor:
        def execute(self, query):
            assert "CREATE TABLE IF NOT EXISTS weather" in query

        def close(self):
            pass

    class MockConnection:
        def cursor(self):
            return MockCursor()

        def commit(self):
            pass

    connection = MockConnection()

    from src.load import create_weather_table

    create_weather_table(connection)

def test_insert_weather_data():

    sample_data = {
        "temperature": 25.5,
        "humidity": 60,
        "wind_speed": 12.3,
        "timestamp": "2026-12-19T15:30"
    }

    class MockCursor:
        def execute(self, query, values):
            assert "INSERT INTO weather" in query
            assert "ON CONFLICT (timestamp) DO NOTHING" in query
            assert values == (
                25.5,
                60,
                12.3,
                "2026-12-19T15:30"
            )

        def close(self):
            pass

    class MockConnection:
        def cursor(self):
            return MockCursor()

        def commit(self):
            pass

    connection = MockConnection()

    from src.load import insert_weather_data

    insert_weather_data(connection, sample_data)

def test_run_pipeline(monkeypatch):

    calls = []

    monkeypatch.setattr(main, "extract_weather_data", lambda: calls.append("extract") or {})
    monkeypatch.setattr(main, "save_weather_data", lambda data: calls.append("save_raw"))
    monkeypatch.setattr(main, "load_weather_data", lambda: {})
    monkeypatch.setattr(main, "transform_weather_data", lambda data: calls.append("transform") or {})
    monkeypatch.setattr(main, "save_transformed_data", lambda data: calls.append("save_transformed"))
    monkeypatch.setattr(main, "load_transformed_data", lambda: calls.append("load_transformed") or {})

    class MockConnection:
        def close(self):
            calls.append("close")

    monkeypatch.setattr(main, "connect_to_database", lambda: MockConnection())
    monkeypatch.setattr(main, "create_weather_table", lambda connection: calls.append("create_table"))
    monkeypatch.setattr(main, "insert_weather_data", lambda connection, data: calls.append("insert"))

    main.run_pipeline()

    assert calls == [
        "extract",
        "save_raw",
        "transform",
        "save_transformed",
        "load_transformed",
        "create_table",
        "insert",
        "close"
    ]