# Notes API

A RESTful Notes API built with **FastAPI** as the backend demonstration project for a backend development bootcamp.

The project demonstrates the fundamentals of backend development, from designing HTTP endpoints and handling requests to implementing authentication, integrating a relational database, and organizing a maintainable backend application.

## Features

- **User Authentication:** User registration and login.
- **Password Hashing:** Secure password storage using password hashing.
- **Notes Management:** Create, retrieve, update, and delete notes.
- **Database Integration:** PostgreSQL database with SQLAlchemy ORM.
- **Dependency Injection:** Reusable dependencies for database sessions and authentication.
- **Request Validation:** Pydantic schemas for validating incoming data.
- **Environment Configuration:** Environment variables managed through `.env`.
- **Interactive API Documentation:** Automatically generated Swagger UI and ReDoc documentation.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| SQLAlchemy | ORM and database operations |
| PostgreSQL | Relational database |
| Pydantic | Data validation |
| uv | Python package and project manager |

## Project Structure

```text
├── config/
│   ├── db.py
│   ├── hash.py
│   └── settings.py
├── controllers/
│   ├── notes.py
│   └── users.py
├── dependencies/
│   └── auth.py
├── models/
│   ├── note.py
│   └── user.py
├── routers/
│   ├── notes.py
│   └── users.py
├── main.py
├── schemas.py
├── pyproject.toml
├── uv.lock
├── .env.example
└── README.md
```

### Architecture

The application follows a modular architecture:

- **config:** Database connection, password hashing utilities, and application settings.
- **controllers:** Business logic for users and notes.
- **dependencies:** Reusable dependencies, including authentication.
- **models:** SQLAlchemy database models.
- **routers:** API endpoints and route definitions.
- **schemas.py:** Pydantic schemas for request and response validation.
- **main.py:** Application entry point.

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.13+
- PostgreSQL
- [uv](https://docs.astral.sh/uv/)

### 1. Clone the repository

```bash
git clone https://github.com/Abderrahmane868/bootcamp_live_coding
cd bootcamp_live_coding
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables


Update `.env` with your configuration, including your PostgreSQL database connection URL and any required authentication settings based on the provided example.

**Never commit your actual `.env` file or expose your secrets.**

### 4. Run the application

```bash
uv run fastapi dev main.py
```

The API will be available at:

```text
http://localhost:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, visit:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

You can explore endpoints, inspect request schemas, and test API requests directly from the browser.

## Environment Variables

Refer to `.env.example` for the required environment variables.

Copy it into `.env` and provide your own local configuration before running the application.

## Purpose

This project was developed as a live-coding demonstration during a backend development bootcamp.

Its purpose is to put backend development concepts into practice through a small but functional application, giving participants an example of how different backend components work together.

## License

This project is available for educational purposes.
