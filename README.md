# Job Application Tracker API

A RESTful API built using Python and FastAPI to manage and track job applications efficiently. The application allows users to create, view, update, filter, and delete job application records using a SQLite database.

## Features

- Create new job applications
- Retrieve all job applications
- Retrieve a specific job application by ID
- Update job application details
- Partially update job application details
- Delete job applications
- Filter jobs by company, role, and status
- Pagination using skip and limit
- Input validation using Pydantic
- Interactive API documentation using Swagger UI

## Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Postman
- Git & GitHub

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/jobs` | Create a job application |
| GET | `/jobs` | Retrieve all jobs with filtering and pagination |
| GET | `/jobs/{job_id}` | Retrieve a job by ID |
| PUT | `/jobs/{job_id}` | Update a job application |
| PATCH | `/jobs/{job_id}` | Partially update a job application |
| DELETE | `/jobs/{job_id}` | Delete a job application |

## Job Application Status

- Applied
- Interview
- Rejected
- Offer
- Selected

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kartikthakur23/Job-Application-Tracker-API.git
cd Job-Application-Tracker-API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

## API Documentation

After running the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Database

The application uses SQLite for persistent data storage and SQLAlchemy as the ORM for database operations.

## Project Purpose

This project was developed to strengthen practical knowledge of backend development, REST APIs, database integration, CRUD operations, request validation, and API testing.

## Author

**Kartik Thakur**

GitHub: [kartikthakur23](https://github.com/kartikthakur23)