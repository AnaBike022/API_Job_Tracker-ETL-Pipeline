
# Live API Job Tracker: ETL Pipeline

# Overview
This project implements a robust production-style ETL (Extract, Transform, Load) pipeline designed to automate the collection and storage of real-time or live job market data from the RemoteOK API, process it, and stores it in a PostgreSQL database for downstream analytics. By transitioning from static CSV files to live data streams, this tool provides real-time insights into the "Data" and "Engineer" job markets

The pipeline is designed to demonstrate data engineering best practices, including API integration, data transformation, and database loading using Python.

# Technical Architecture (RemoteOK API  →  Extract  →  Transform  →  Load  →  PostgreSQL Database)
The pipeline is built using Python, Pandas, and SQLAlchemy, following a modular functional design.

# Extraction
Connects with the RemoteOK API using the Requests library. It then retrieves job listings in JSON format and skips metadata for clean ingestion

# Transformation:
Leverages Pandas for sophisticated data cleaning, including regex-based filtering and data structure flattening. Converts raw JSON into a structured DataFrame and filters roles containing "data" and "engineer" and converts list-based tags into readable strings.

# Loading: 
Utilizes SQLAlchemy to interface with a PostgreSQL data warehouse for persistent storage. 

# Core Features
This ETL pipeline automates Data Ingestion from a live API using custom User-Agent headers to ensure reliable access. The system performs Data Sanitization by using The Slice to skip legal disclaimers and The Filter to isolate roles containing "data" or "engineer" keywords. To ensure database compatibility, The Flattening converts nested list structures into SQL-friendly strings. Finally, the project implements Secure Credential Management by leveraging .env files to safely load cleaned data into a PostgreSQL warehouse.

# Environment Configuration
Create a .env file in the root directory to synchronze with the Postgresql database.


# Why This Project Matters
This project reflects real-world data engineering tasks on building scalable pipelines, working with external APIs and cleaning and structuring raw data. This project also shows leveage on persisting data for analytics and decision-making and demonstrates the ability to bridge raw data and actionable insights, a critical skill in data engineering and analytics roles.

