# Real-Time Weather Streaming Using Kafka

A real-time data engineering pipeline that extracts live weather data from the OpenWeather API, streams it through Apache Kafka, and loads it into a PostgreSQL database using Python.

## Overview

This project demonstrates an end-to-end streaming architecture:
1. **Extract**: Fetches current weather metrics from the OpenWeather REST API (`weather_extract.py`).
2. **Produce**: Serializes the weather payload as JSON and publishes it to a Kafka topic (`weather_producer.py`).
3. **Consume & Load**: Subscribes to the Kafka topic, deserializes incoming messages, and inserts the structured records into PostgreSQL (`weather_consumer.py`).

## Project Structure

```text
Real-Time-Weather-Streaming-Using-Kafka/
├── .gitignore
├── weather_extract.py      # Fetches live weather data from OpenWeather API
├── weather_producer.py     # Publishes extracted weather events to a Kafka topic
└── weather_consumer.py     # Consumes Kafka messages and loads them into PostgreSQL
```
<img width="1344" height="756" alt="image_8bee20a3" src="https://github.com/user-attachments/assets/8753fe22-3dc2-49b8-90b2-f4ad9fcb4af3" />

## Tech Stack

* **Language**: Python 3
* **Message Broker**: Apache Kafka (Docker / Docker Compose)
* **Database**: PostgreSQL
* **Data Source**: OpenWeather API
* **Key Libraries**: `kafka-python`, `psycopg2` (or `psycopg2-binary`), `requests`, `python-dotenv`

## Prerequisites

* Python 3.8+
* Docker & Docker Compose (for running Kafka and Zookeeper/KRaft locally)
* A running PostgreSQL instance
* An active OpenWeather API key

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com
   cd Real-Time-Weather-Streaming-Using-Kafka
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install requests kafka-python psycopg2-binary python-dotenv
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root (ensure `.env` is listed in `.gitignore`) and add your credentials:
   ```env
   OPENWEATHER_API_KEY=your_api_key_here
   KAFKA_BOOTSTRAP_SERVERS=localhost:9092
   KAFKA_TOPIC=weather_topic
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=weather_db
   DB_USER=postgres
   DB_PASSWORD=your_db_password
   ```

5. **Prepare the PostgreSQL table**
   Create the target table in your PostgreSQL database to store the incoming weather records (adjust columns as needed to match `weather_consumer.py`):
   ```sql
   CREATE TABLE IF NOT EXISTS weather_data (
       id SERIAL PRIMARY KEY,
       city VARCHAR(100),
       temperature NUMERIC,
       humidity INT,
       weather_description VARCHAR(255),
       recorded_at TIMESTAMP
   );
   ```

## Usage

1. **Start your Kafka broker** (e.g., via `docker compose up -d`).
2. **Start the Kafka consumer** in one terminal to listen for incoming events and write to PostgreSQL:
   ```bash
   python weather_consumer.py
   ```
3. **Run the Kafka producer** in a second terminal to fetch and stream weather data:
   ```bash
   python weather_producer.py
   ```

## Future Improvements

* Add a `requirements.txt` and `docker-compose.yml` directly to the repository for one-command setup.
* Orchestrate periodic ingestion or monitoring with Apache Airflow.
* Add dead-letter queue (DLQ) handling and schema validation for malformed API responses.
