# Loan Management API - User Guide

This guide provides detailed instructions on how to set up, run, and use the Loan Management API.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Using the API](#using-the-api)
  - [API Documentation](#api-documentation)
  - [API Endpoints](#api-endpoints)
  - [Example API Requests](#example-api-requests)
- [Troubleshooting](#troubleshooting)

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+**: The application is built with Python and requires version 3.8 or higher.
- **pip**: Python's package installer, used to install dependencies.
- **Git** (optional): For cloning the repository.

You can check your Python version by running:

```bash
python --version
```

## Installation

Follow these steps to set up the project:

1. **Clone or download the repository**:

   ```bash
   git clone https://github.com/yourusername/loan-management-api.git
   cd loan-management-api
   ```

   Alternatively, you can download and extract the ZIP file from the repository.

2. **Create and activate a virtual environment** (recommended):

   On Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   On macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

   This will install all required packages:
   - fastapi==0.104.1
   - uvicorn==0.23.2
   - sqlalchemy==2.0.23
   - pydantic==2.4.2
   - python-dateutil==2.8.2
   - pytest==7.4.3
   - httpx==0.25.1

## Running the Application

There are two ways to run the application:

### Method 1: Using Uvicorn directly

```bash
uvicorn app.main:app --reload
```

This command starts the application with auto-reload enabled, which is useful during development as it automatically restarts the server when code changes are detected.

### Method 2: Running the main.py file

```bash
python -m app.main
```

This method runs the application directly from the main.py file, which also uses Uvicorn but with predefined settings (host="0.0.0.0", port=8000, reload=True).

### Accessing the Application

Once the application is running, you can access it at:

- **API Base URL**: http://127.0.0.1:8000
- **API Documentation (Swagger UI)**: http://127.0.0.1:8000/docs
- **Alternative Documentation (ReDoc)**: http://127.0.0.1:8000/redoc

## Using the API

### Sample API Client

A sample Python script is provided to demonstrate how to interact with the API programmatically. The script `sample_api_client.py` shows how to:

1. Create a new loan
2. Retrieve the created loan
3. List loans with filtering
4. Update a loan
5. Delete a loan
6. Verify the deletion

To run the sample script:

1. Install the requests library (if not already installed):
   ```bash
   pip install requests
   ```

2. Make sure the API is running at http://127.0.0.1:8000

3. Run the script:
   ```bash
   python sample_api_client.py
   ```

The script will output the results of each API call, showing both the HTTP status code and the response body.

### API Documentation

The API comes with built-in documentation:

1. **Swagger UI**: Provides an interactive interface to explore and test the API endpoints.
   - Access at: http://127.0.0.1:8000/docs
   - You can execute requests directly from the browser.

2. **ReDoc**: Offers a more readable documentation format.
   - Access at: http://127.0.0.1:8000/redoc
   - Good for understanding the API structure.

### API Endpoints

The API provides the following endpoints for managing loan transactions:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/loans` | List all loans with optional filtering and pagination |
| GET | `/loans/{loan_id}` | Get a specific loan by ID |
| POST | `/loans` | Create a new loan |
| PUT | `/loans/{loan_id}` | Update an existing loan |
| DELETE | `/loans/{loan_id}` | Delete a loan |

### Example API Requests

Below are examples of how to use each endpoint using curl. You can also use tools like Postman or the built-in Swagger UI.

#### 1. Create a New Loan

**Request:**

```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/loans/' \
  -H 'Content-Type: application/json' \
  -d '{
  "customer_name": "John Doe",
  "customer_id": "JD12345",
  "loan_amount": 10000,
  "interest_rate": 5.5,
  "loan_term_months": 24,
  "loan_start_date": "2025-08-09T00:00:00",
  "is_approved": false
}'
```

**Response:**

```json
{
  "customer_name": "John Doe",
  "customer_id": "JD12345",
  "loan_amount": 10000,
  "interest_rate": 5.5,
  "loan_term_months": 24,
  "loan_start_date": "2025-08-09T00:00:00",
  "is_approved": false,
  "id": 1,
  "loan_end_date": "2027-08-09T00:00:00",
  "created_at": "2025-08-09T21:30:00",
  "updated_at": "2025-08-09T21:30:00"
}
```

#### 2. Get a Specific Loan

**Request:**

```bash
curl -X 'GET' 'http://127.0.0.1:8000/loans/1'
```

**Response:**

```json
{
  "customer_name": "John Doe",
  "customer_id": "JD12345",
  "loan_amount": 10000,
  "interest_rate": 5.5,
  "loan_term_months": 24,
  "loan_start_date": "2025-08-09T00:00:00",
  "is_approved": false,
  "id": 1,
  "loan_end_date": "2027-08-09T00:00:00",
  "created_at": "2025-08-09T21:30:00",
  "updated_at": "2025-08-09T21:30:00"
}
```

#### 3. List All Loans

**Request:**

```bash
curl -X 'GET' 'http://127.0.0.1:8000/loans/'
```

**Response:**

```json
{
  "total": 1,
  "page": 1,
  "page_size": 100,
  "items": [
    {
      "customer_name": "John Doe",
      "customer_id": "JD12345",
      "loan_amount": 10000,
      "interest_rate": 5.5,
      "loan_term_months": 24,
      "loan_start_date": "2025-08-09T00:00:00",
      "is_approved": false,
      "id": 1,
      "loan_end_date": "2027-08-09T00:00:00",
      "created_at": "2025-08-09T21:30:00",
      "updated_at": "2025-08-09T21:30:00"
    }
  ]
}
```

#### 4. Filter Loans

**Request:**

```bash
curl -X 'GET' 'http://127.0.0.1:8000/loans/?customer_name=John&min_amount=5000'
```

**Response:**

```json
{
  "total": 1,
  "page": 1,
  "page_size": 100,
  "items": [
    {
      "customer_name": "John Doe",
      "customer_id": "JD12345",
      "loan_amount": 10000,
      "interest_rate": 5.5,
      "loan_term_months": 24,
      "loan_start_date": "2025-08-09T00:00:00",
      "is_approved": false,
      "id": 1,
      "loan_end_date": "2027-08-09T00:00:00",
      "created_at": "2025-08-09T21:30:00",
      "updated_at": "2025-08-09T21:30:00"
    }
  ]
}
```

#### 5. Update a Loan

**Request:**

```bash
curl -X 'PUT' \
  'http://127.0.0.1:8000/loans/1' \
  -H 'Content-Type: application/json' \
  -d '{
  "loan_amount": 15000,
  "is_approved": true
}'
```

**Response:**

```json
{
  "customer_name": "John Doe",
  "customer_id": "JD12345",
  "loan_amount": 15000,
  "interest_rate": 5.5,
  "loan_term_months": 24,
  "loan_start_date": "2025-08-09T00:00:00",
  "is_approved": true,
  "id": 1,
  "loan_end_date": "2027-08-09T00:00:00",
  "created_at": "2025-08-09T21:30:00",
  "updated_at": "2025-08-09T21:35:00"
}
```

#### 6. Delete a Loan

**Request:**

```bash
curl -X 'DELETE' 'http://127.0.0.1:8000/loans/1'
```

**Response:**

No content (HTTP 204)

### Pagination

The GET `/loans` endpoint supports pagination:

```bash
curl -X 'GET' 'http://127.0.0.1:8000/loans/?skip=0&limit=10'
```

Parameters:
- `skip`: Number of loans to skip (default: 0)
- `limit`: Maximum number of loans to return (default: 100, max: 100)

## Troubleshooting

### Common Issues

1. **Port already in use**

   If you see an error like "Address already in use", another process is using port 8000. You can:
   
   - Find and stop the process using port 8000
   - Use a different port:
     ```bash
     uvicorn app.main:app --port 8080 --reload
     ```

2. **Database errors**

   Since the application uses an in-memory SQLite database, data is lost when the application restarts. This is by design. If you need persistent storage, you would need to modify the database configuration in `app/database.py`.

3. **Module not found errors**

   If you see "ModuleNotFoundError", ensure:
   
   - You've installed all dependencies: `pip install -r requirements.txt`
   - You're running the commands from the project root directory
   - Your virtual environment is activated (if you're using one)

4. **Validation errors**

   If your API requests are rejected with 422 Unprocessable Entity errors, check:
   
   - The request body format matches the expected schema
   - All required fields are provided
   - Field values meet the validation criteria (e.g., positive numbers for amounts)

### Getting Help

If you encounter issues not covered here:

1. Check the FastAPI documentation: https://fastapi.tiangolo.com/
2. Examine the error messages in the terminal where the application is running
3. Use the interactive API documentation at `/docs` to ensure your requests are properly formatted