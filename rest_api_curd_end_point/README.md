# Loan Management API

A RESTful API for managing loan transactions built with FastAPI and SQLAlchemy.

## Quick Links

- [Quick Start Guide](QUICK_START.md) - Get up and running in minutes
- [Run Instructions](RUN_INSTRUCTIONS.md) - Step-by-step guide to run the project
- [User Guide](USER_GUIDE.md) - Comprehensive documentation with examples
- [Architecture Diagrams](colorful_architecture_diagram.jpg) - Visual representation of the API architecture
- [Known Issues](top_5_issues.md) - Current limitations and issues

## Features

- Full CRUD operations for loan transactions
- Request validation using Pydantic models
- Filtering and pagination for loan listings
- In-memory SQLite database (resets on restart)
- Comprehensive unit tests
- Automatic API documentation with Swagger UI

## Project Structure

```
loan-management-api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application setup
│   ├── database.py          # Database configuration
│   ├── schemas.py           # Pydantic models for request/response
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── loan.py          # Loan model
│   └── routers/             # API endpoints
│       ├── __init__.py
│       └── loans.py         # Loan endpoints
└── tests/
    ├── __init__.py
    └── test_loans.py        # Unit tests for loan endpoints
```

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/loan-management-api.git
   cd loan-management-api
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

Start the application with Uvicorn:

```
uvicorn app.main:app --reload
```

The API will be available at http://127.0.0.1:8000

## API Documentation

Once the application is running, you can access the interactive API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

### Loans

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/loans` | List all loans with optional filtering and pagination |
| GET | `/loans/{loan_id}` | Get a specific loan by ID |
| POST | `/loans` | Create a new loan |
| PUT | `/loans/{loan_id}` | Update an existing loan |
| DELETE | `/loans/{loan_id}` | Delete a loan |

### Filtering, Sorting, and Pagination

The GET `/loans` endpoint supports the following query parameters:

#### Filtering Parameters:
- `customer_name`: Filter by customer name (partial match)
- `customer_id`: Filter by customer ID (exact match)
- `min_amount`: Filter by minimum loan amount
- `max_amount`: Filter by maximum loan amount
- `is_approved`: Filter by approval status (true/false)

#### Sorting Parameters:
- `sort_by`: Field to sort by (e.g., loan_amount, customer_name, loan_start_date)
- `sort_order`: Sort order (asc or desc, default: asc)

#### Pagination Parameters:
- `skip`: Number of loans to skip (default: 0)
- `limit`: Maximum number of loans to return (default: 100, max: 100)

Examples:
```
# Filtering and pagination
GET /loans?skip=0&limit=10&customer_name=John&min_amount=5000

# Sorting by loan amount in descending order
GET /loans?sort_by=loan_amount&sort_order=desc

# Combining filtering, sorting, and pagination
GET /loans?customer_name=John&sort_by=loan_start_date&sort_order=desc&limit=5
```

## Running Tests

Run the tests using pytest:

```
pytest
```

## Loan Model

The loan model includes the following fields:

- `id`: Unique identifier (auto-generated)
- `customer_name`: Name of the customer
- `customer_id`: Unique identifier for the customer
- `loan_amount`: Amount of the loan
- `interest_rate`: Annual interest rate as a percentage
- `loan_term_months`: Duration of the loan in months
- `loan_start_date`: Start date of the loan
- `loan_end_date`: End date of the loan (calculated based on start date and term)
- `is_approved`: Approval status of the loan
- `created_at`: Timestamp when the loan was created
- `updated_at`: Timestamp when the loan was last updated

## Notes

- The application uses an in-memory SQLite database, so all data will be reset when the application restarts.
- In a production environment, you would want to use a persistent database and configure proper authentication and authorization.