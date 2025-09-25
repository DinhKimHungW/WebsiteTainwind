# Simple Blog Post API

This is a simple RESTful API for managing blog posts, built with Python, FastAPI, and Pydantic.

## Project Description

This API provides endpoints for creating, reading, updating, and deleting blog posts. It uses an in-memory database, so all data will be lost when the application is restarted.

## Features

- Create a new blog post.
- Retrieve a list of all blog posts.
- Retrieve a single blog post by its ID.
- Update an existing blog post.
- Delete a blog post.

## Setup and Installation

### 1. Create a Virtual Environment

It is recommended to use a virtual environment to manage the project's dependencies.

**On macOS and Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install Dependencies

Install the required packages from the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

## Running the Application

To run the application locally, use `uvicorn`:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`. You can access the interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

## Running Tests

To run the unit tests, use `pytest`:

```bash
pytest
```

This will discover and run all the tests in the `tests/` directory.