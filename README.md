# Data Cleaning Pipeline – Delivery Dataset

This project contains a simple and modular data cleaning pipeline for a delivery behavior dataset.
The pipeline prepares raw data for analysis, visualization, or machine learning tasks.

## Project Structure

src/
- main.py
- config.py
- data_loader.py
- cleaning.py
- preprocessing.py
- output.py

## Pipeline Steps

1. Load the raw dataset
2. Standardize column names and categorical values
3. Convert date, time, and categorical data types
4. Handle missing values
5. Export the cleaned dataset

## Requirements

- Python 3.9+
- pandas

## How to Run

1. Set the dataset path in `config.py`
2. Run:

python src/main.py

## Output

The pipeline generates a cleaned CSV file ready for analysis:

dataset_limpio_para_analisis.csv

## Notes

This project is intentionally simple and focuses on clarity and modular design.
Each module has a single responsibility.
