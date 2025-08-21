# Finance_Finance-Tracker_30178
Finance Tracker
A Python-based web application for tracking and managing business revenue and expenses. This application uses Streamlit for a user-friendly frontend interface and Psycopg2 to connect with a PostgreSQL database, providing a robust solution for financial health monitoring.

Features
Dashboard: A quick overview of key financial metrics, including total transactions, revenue, and expenses.

Business Insights: Calculates and displays Net Income (Total Revenue - Total Expense) for immediate financial health assessment.

CRUD Operations: Easily Create, Read, Update, and Delete financial transactions.

Data Filtering & Sorting: Filter transactions by type (Revenue or Expense) and sort by amount or transaction_date.

Database Integration: Securely stores all transaction data in a PostgreSQL database.

Modular Code: The application is split into two files, frontend_fin.py and backend_fin.py, following a clear separation of concerns for easy maintenance.

Technical Stack
Frontend: Streamlit

Backend: Python

Database: PostgreSQL

Database Connector: Psycopg2

Data Manipulation: Pandas

Dependency Management: pip

Getting Started
Prerequisites
Python 3.7+

PostgreSQL database server

Access to a terminal or command prompt

Installation
Clone the repository:

Bash

git clone https://github.com/yourusername/your-repository-name.git
cd finance-tracker
Install the required Python libraries:

Bash

pip install streamlit psycopg2-binary pandas
Database Setup
Create a PostgreSQL Database:
Open your PostgreSQL client (e.g., psql) and create a new database.

SQL

CREATE DATABASE finance_tracker;
Update Database Credentials:
Open backend_fin.py and replace the placeholder variables with your PostgreSQL connection details.

Python

DB_HOST = "your_db_host"
DB_NAME = "finance_tracker"
DB_USER = "your_db_user"
DB_PASSWORD = "your_db_password"
Initialize the Database Table:
The transactions table will be created automatically when you run backend_fin.py for the first time.

Usage
Run the application from your terminal:

Bash

streamlit run frontend_fin.py
Access the App:
Your web browser will automatically open the application at http://localhost:8501.

Project Structure
.
├── frontend_fin.py      # Streamlit user interface
├── backend_fin.py       # Database connection and logic
└── README.md
frontend_fin.py: Contains all the Streamlit code for the user interface, including the dashboard, forms, and data display. It calls functions from backend_fin.py to interact with the database.

backend_fin.py: Manages the database connection and defines all the core functions for CRUD operations, data filtering, and aggregation.

