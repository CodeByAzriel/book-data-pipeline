# Book Data Pipeline

## Overview
The **Book Data Pipeline** is a Python-based ETL (Extract, Transform, Load) project that fetches book data from a public API, processes it, and stores it in a MySQL database. The pipeline demonstrates practical skills in data engineering, including API integration, data transformation, and database management.

This project is ideal for showcasing backend and data pipeline skills for software engineering or data-related roles.

---

## Features

- **Data Extraction**: Fetches book information from the Open Library API.
- **Data Transformation**: Cleans and structures data for analysis and storage.
- **Data Loading**: Inserts the processed data into a MySQL database.
- **Reusable Pipeline**: Modular design with separate Python scripts for extraction, transformation, and loading.

---


## Installation

1. **Clone the repository**
```bash
git clone https://github.com/CodeByAzriel/book-data-pipeline.git
cd book-data-pipeline
python -m venv .venv
.\.venv\Scripts\activate   # Windows
# OR
source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
CREATE DATABASE book_pipeline;
USE book_pipeline;

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    author VARCHAR(255),
    year INT
);
python extract_books.py
python transform_books.py
USE book_pipeline;
SELECT * FROM books;

python extract_books.py
python transform_books.py
USE book_pipeline;
SELECT * FROM books;

