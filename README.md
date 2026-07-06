# 🚀 Basic Pipeline ETL

A simple **ETL (Extract, Transform, Load)** pipeline built with Python that retrieves exchange rate data from a public API, transforms it using **Pandas**, and loads it into a **PostgreSQL** database running inside a **Docker** container.

This project was created to practice fundamental **Data Engineering** concepts, including API integration, data transformation, relational databases, environment variables, and containerization.

---

# 📚 Table of Contents

* [Overview](#-overview)
* [Architecture](#-architecture)
* [Technologies](#-technologies)
* [Project Structure](#-project-structure)
* [Pipeline Workflow](#-pipeline-workflow)
* [Getting Started](#-getting-started)
* [Environment Variables](#-environment-variables)
* [Database](#-database)
* [Data Transformations](#-data-transformations)
* [Implemented Features](#-implemented-features)
* [Future Improvements](#-future-improvements)

---

# 📖 Overview

This project implements the three classic stages of an ETL pipeline:

### 🔹 Extract

Exchange rate data is retrieved from the public AwesomeAPI using the `requests` library.

API used:

https://economia.awesomeapi.com.br/

---

### 🔹 Transform

The extracted JSON data is processed with Pandas by performing:

* JSON to DataFrame conversion
* Column renaming
* Numeric type conversion
* Date conversion
* Data preparation for database insertion

---

### 🔹 Load

The transformed data is inserted into a PostgreSQL database using SQLAlchemy.

The database runs inside a Docker container managed by Docker Compose, making the project easy to reproduce on any machine.

---

# 🏗 Architecture

```text
                  AwesomeAPI
                       │
                       ▼
               requests (Extract)
                       │
                       ▼
             pandas (Transform)
                       │
                       ▼
                SQLAlchemy
                       │
                       ▼
        PostgreSQL (Docker)
```

---

# 🛠 Technologies

* Python 3
* Pandas
* Requests
* SQLAlchemy
* psycopg2
* PostgreSQL
* Docker
* Docker Compose
* python-dotenv

---

# 📂 Project Structure

```text
basic-pipeline-etl/
│
├── main.py
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# 🔄 Pipeline Workflow

```text
Public API
     │
     ▼
Data Extraction (requests)
     │
     ▼
JSON Response
     │
     ▼
Data Transformation (Pandas)
     │
     ▼
Data Loading (SQLAlchemy)
     │
     ▼
PostgreSQL (Docker)
```

---

# ⚙ Getting Started

## 1. Clone the repository

```bash
git clone https://github.com/Adeiltonkali/Basic-Pipeline-ETL.git

cd Basic-Pipeline-ETL
```

---

## 2. Create a virtual environment

### Linux / macOS

```bash
python -m venv .venv

source .venv/bin/activate
```

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

---

## 3. Install the dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure the environment variables

Create a `.env` file based on the provided `.env.example`.

Example:

```env
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=etl_db
DB_HOST=localhost
DB_PORT=5433
```

---

## 5. Start the PostgreSQL container

```bash
docker compose up -d
```

Verify that the container is running:

```bash
docker ps
```

---

## 6. Run the pipeline

```bash
python main.py
```

Expected output:

```text
INFO - Fetching exchange rates from AwesomeAPI...
INFO - 3 rows inserted into table "cotacoes"
```

---

# 🌱 Environment Variables

| Variable    | Description         |
| ----------- | ------------------- |
| DB_USER     | PostgreSQL username |
| DB_PASSWORD | PostgreSQL password |
| DB_NAME     | Database name       |
| DB_HOST     | Database host       |
| DB_PORT     | Database port       |

---

# 🗄 Database

The pipeline automatically creates the following table:

```text
cotacoes
```

Example query:

```sql
SELECT * FROM cotacoes;
```

The table includes the following fields:

* par_moeda
* moeda_origem
* moeda_destino
* nome_par
* preco_maximo
* preco_minimo
* preco_compra
* preco_venda
* variacao_nominal
* variacao_porcentagem
* timestamp_unix
* create_date

---

# 🔧 Data Transformations

During the transformation stage, the pipeline performs:

* JSON to DataFrame conversion.
* Column renaming for better readability.
* Numeric column conversion to `float`.
* Unix timestamp conversion to `int`.
* Conversion of the `create_date` column to `datetime`.

---

# ✅ Implemented Features

* REST API integration
* ETL pipeline architecture
* Data transformation using Pandas
* PostgreSQL integration with SQLAlchemy
* Dockerized database
* Environment variable management with `python-dotenv`
* Logging for execution monitoring
* Exception handling
* Automatic table creation

---

# 🚀 Future Improvements

Potential enhancements include:

* Incremental data loading
* Unit tests
* Pipeline scheduling
* Execution metrics
* Apache Airflow orchestration
* Cloud deployment (AWS, Azure or GCP)

---

# 👨‍💻 Author

Developed as a portfolio project to practice Data Engineering concepts, including ETL pipelines, API integration, SQL, Docker, and PostgreSQL.
