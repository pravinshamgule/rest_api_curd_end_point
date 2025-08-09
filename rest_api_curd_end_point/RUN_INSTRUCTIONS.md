# How to Run the Loan Management API

This document provides step-by-step instructions for running the Loan Management API project.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Step 1: Clone or Download the Repository

```bash
git clone https://github.com/yourusername/loan-management-api.git
cd loan-management-api
```

Or download and extract the ZIP file, then navigate to the extracted directory.

## Step 2: Set Up a Virtual Environment (Optional but Recommended)

### On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages including:
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- Python-dateutil
- Pytest
- Requests

## Step 4: Run the API Server

### Method 1: Using Uvicorn Directly (Recommended for Development)

```bash
uvicorn app.main:app --reload
```

This starts the server with auto-reload enabled, which automatically restarts the server when code changes are detected.

### Method 2: Running the Main Module

```bash
python -m app.main
```

This runs the application directly from the main.py file.

## Step 5: Verify the API is Running

Open your web browser and navigate to:

```
http://127.0.0.1:8000
```

You should see a welcome message.

## Step 6: Explore the API Documentation

Open your web browser and navigate to:

```
http://127.0.0.1:8000/docs
```

This will open the Swagger UI where you can explore and test all API endpoints.

## Step 7: Run the Sample API Client (Optional)

To see the API in action with a sample client:

```bash
python sample_api_client.py
```

This will demonstrate creating, reading, updating, and deleting loans.

## Step 8: Run Tests (Optional)

To run the test suite:

```bash
pytest
```

## Troubleshooting

### Port Already in Use

If you see an error like "Address already in use", another process is using port 8000. You can:

```bash
# Find the process using port 8000
# On Windows:
netstat -ano | findstr :8000

# On macOS/Linux:
lsof -i :8000

# Kill the process or use a different port:
uvicorn app.main:app --port 8080 --reload
```

### Database Resets on Restart

The API uses an in-memory SQLite database, so all data is reset when the server restarts. This is by design.

### Need More Help?

- See [USER_GUIDE.md](USER_GUIDE.md) for comprehensive documentation
- See [QUICK_START.md](QUICK_START.md) for a quick overview
- Check [top_5_issues.md](top_5_issues.md) for known issues