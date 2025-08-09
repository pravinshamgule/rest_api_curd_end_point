# Loan Management API - Quick Start Guide

This quick start guide will help you get the Loan Management API up and running in minutes.

## Prerequisites

- Python 3.8+
- pip (Python package installer)

## Setup in 3 Steps

### 1. Install Dependencies

```bash
# Clone or download the repository (if you haven't already)
# cd to the project directory

# Install required packages
pip install -r requirements.txt
```

### 2. Run the API

```bash
# Start the API server
uvicorn app.main:app --reload
```

The API will be available at http://127.0.0.1:8000

### 3. Use the API

#### Interactive Documentation

Open your browser and navigate to:
- http://127.0.0.1:8000/docs

This Swagger UI interface allows you to explore and test all API endpoints directly from your browser.

#### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/loans` | List all loans |
| GET | `/loans/{loan_id}` | Get a specific loan |
| POST | `/loans` | Create a new loan |
| PUT | `/loans/{loan_id}` | Update a loan |
| DELETE | `/loans/{loan_id}` | Delete a loan |

## Quick Example: Creating a Loan

Using curl:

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

Using Python:

```python
import requests

response = requests.post(
    "http://127.0.0.1:8000/loans/",
    headers={"Content-Type": "application/json"},
    json={
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": 10000,
        "interest_rate": 5.5,
        "loan_term_months": 24,
        "loan_start_date": "2025-08-09T00:00:00",
        "is_approved": False
    }
)

print(response.json())
```

## Sample Script

A complete sample script is provided in `sample_api_client.py` that demonstrates all CRUD operations:

```bash
# Install requests if you haven't already
pip install requests

# Run the sample script
python sample_api_client.py
```

## Next Steps

- For detailed instructions, see [USER_GUIDE.md](USER_GUIDE.md)
- For API architecture details, see the architecture diagrams in the project root
- For known issues, see [top_5_issues.md](top_5_issues.md)

## Notes

- The API uses an in-memory SQLite database, so all data is reset when the server restarts
- No authentication is required for this demo API