# Campus Event Registration Data Pipeline

## Overview
This project simulates a real-world data engineering pipeline for managing campus event registrations.

## Features
- Data Generation using Python
- ETL Pipeline (Ingest → Transform → Load)
- SQL-based Data Analysis
- Spark-like Processing (Simulated)
- Data Quality Checks
- Airflow DAG (Simulated)
- Streamlit Dashboard

## Project Structure
- data/ → datasets
- scripts/ → ETL scripts
- spark/ → processing layer
- airflow/ → orchestration
- outputs/ → reports
- app.py → Streamlit dashboard

## How to Run

### Run Pipeline
```bash
python scripts/run_pipeline.py