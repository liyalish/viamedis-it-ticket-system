# Internal IT Support Ticket System

Prototype of an internal IT support ticket system for Viamedis Kosshy Medical Center.

## Project Overview

This project is a prototype system designed for managing internal IT support requests in a medical center environment. The system allows medical staff to create IT tickets related to digital systems, network drives, remote access, databases, and IP telephony.

The prototype includes a PostgreSQL database, SQL queries, a Streamlit dashboard, ticket creation, ticket status updates, comments, and status history tracking.

All data used in this project is fictional and created only for demonstration purposes. The project does not contain any real patient data or confidential medical information.

## Main Features

- Create new IT support tickets
- Assign tickets to IT specialists
- Update ticket status
- Add comments to tickets
- Track ticket status history
- View ticket analytics dashboard
- Filter tickets by status, priority, and system
- Analyze tickets by department, system, priority, and date

## Technologies Used

- Python
- PostgreSQL
- SQL
- Pandas
- Streamlit
- Plotly
- psycopg
- python-dotenv

## Project Structure

```text
viamedis-it-ticket-system/
│
├── database/
│   ├── schema.sql
│   ├── insert_data.sql
│   └── queries.sql
│
├── dashboard/
│   ├── app.py
│   └── test_connection.py
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── .env