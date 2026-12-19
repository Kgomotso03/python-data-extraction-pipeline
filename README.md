# Python Data Extraction Pipeline

## Project Overview

This project is an end-to-end data engineering pipeline that extracts weather data from the Open-Meteo API, transforms the raw data into a structured format, and loads it into a PostgreSQL database.

The pipeline is developed using Python and follows the Extract, Transform, Load (ETL) process.

## Technologies Used

- Python
- PostgreSQL
- REST API (Open-Meteo)
- Requests
- psycopg2
- JSON
- python-dotenv
- pytest
- Git (version control)

## Project Structure

```text
python-data-extraction-pipeline/
│
├── data/
│   ├── weather_data.json
│   └── transformed_weather.json
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── tests/
│   └── test_pipeline.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Pipeline Workflow

The project follows the Extract, Transform, Load (ETL) process.

### 1. Extraction
- Connects to the Open-Meteo API.
- Retrieves current weather information.
- Saves the raw response as a JSON file.

### 2. Transformation
- Reads the raw JSON data.
- Extracts temperature, humidity, wind speed and timestamp.
- Saves the transformed data into a structured JSON file.

### 3. Loading
- Connects to PostgreSQL using psycopg2.
- Creates the weather table if it does not exist.
- Inserts transformed weather records.
- Uses a unique timestamp constraint and conflict handling to prevent duplicate records.

### 4. Orchestration
- The main.py file coordinates the extraction, transformation and loading stages.
- Runs the complete pipeline in the correct order.


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Kgomotso03/python-data-extraction-pipeline.git
```

### 2. Navigate to the project directory

```bash
cd python-data-extraction-pipeline
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root and add:

```env
DB_PASSWORD=your_postgresql_password
```

Replace the placeholder with your own PostgreSQL password.


## How to Run the Pipeline

Run the following command from the project root directory:

```bash
python main.py
```

The pipeline will automatically:

1. Extract weather data from the Open-Meteo API.
2. Transform the extracted data.
3. Load the transformed data into PostgreSQL.

## Running Tests

To run the automated tests, execute:

```bash
python -m pytest
```

The tests cover data transformation, JSON file handling, database operations and pipeline orchestration.

The project currently includes 24 passing automated tests.
