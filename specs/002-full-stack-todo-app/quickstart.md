# Quickstart

This document provides the necessary steps to set up and run the full-stack Todo application.

## Prerequisites

- Node.js (v20 or later)
- Python (v3.13 or later)
- `uv` (for Python environment management)
- A Neon Serverless PostgreSQL database
- A Better Auth account

## Environment Variables

Create a `.env` file in the `backend` directory with the following variables:

```
DATABASE_URL="your_neon_database_connection_string"
BETTER_AUTH_SECRET="your_better_auth_secret"
```

Create a `.env.local` file in the `frontend` directory with the following variables:

```
NEXT_PUBLIC_API_BASE_URL="http://localhost:8000"
NEXT_PUBLIC_BETTER_AUTH_URL="your_better_auth_project_url"
```

## Backend Setup (FastAPI)

1.  Navigate to the `backend` directory:
    ```sh
    cd backend
    ```
2.  Create a virtual environment and install dependencies:
    ```sh
    uv venv
    uv pip install -r requirements.txt
    ```
3.  Run the database migrations (assuming Alembic is used):
    ```sh
    alembic upgrade head
    ```
4.  Start the backend server:
    ```sh
    uvicorn src.main:app --reload
    ```
    The API will be available at `http://localhost:8000`.

## Frontend Setup (Next.js)

1.  Navigate to the `frontend` directory:
    ```sh
    cd frontend
    ```
2.  Install dependencies:
    ```sh
    npm install
    ```
3.  Start the frontend development server:
    ```sh
    npm run dev
    ```
    The web application will be available at `http://localhost:3000`.
