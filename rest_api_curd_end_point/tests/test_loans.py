import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta

from app.main import app
from app.database import Base, get_db
from app.models.loan import Loan as LoanModel

# Create a test database
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Setup and teardown for each test
@pytest.fixture
def test_db():
    # Create the tables
    Base.metadata.create_all(bind=engine)
    
    # Create a session
    db = TestingSessionLocal()
    
    try:
        yield db
    finally:
        db.close()
        
    # Drop the tables after the test
    Base.metadata.drop_all(bind=engine)

# Override the get_db dependency
@pytest.fixture
def client(test_db):
    def override_get_db():
        try:
            yield test_db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as c:
        yield c
    
    app.dependency_overrides.clear()

# Test data
@pytest.fixture
def sample_loan_data():
    return {
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": 10000.0,
        "interest_rate": 5.5,
        "loan_term_months": 24,
        "loan_start_date": datetime.now().isoformat(),
        "is_approved": False
    }

# Test creating a loan
def test_create_loan(client, sample_loan_data):
    response = client.post("/loans/", json=sample_loan_data)
    assert response.status_code == 201
    data = response.json()
    assert data["customer_name"] == sample_loan_data["customer_name"]
    assert data["customer_id"] == sample_loan_data["customer_id"]
    assert data["loan_amount"] == sample_loan_data["loan_amount"]
    assert data["interest_rate"] == sample_loan_data["interest_rate"]
    assert data["loan_term_months"] == sample_loan_data["loan_term_months"]
    assert data["is_approved"] == sample_loan_data["is_approved"]
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data
    assert "loan_end_date" in data

# Test getting a loan
def test_read_loan(client, sample_loan_data):
    # First create a loan
    create_response = client.post("/loans/", json=sample_loan_data)
    created_loan = create_response.json()
    loan_id = created_loan["id"]
    
    # Then get the loan
    response = client.get(f"/loans/{loan_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == loan_id
    assert data["customer_name"] == sample_loan_data["customer_name"]

# Test getting all loans with pagination and filtering
def test_read_loans(client, sample_loan_data):
    # Create multiple loans
    client.post("/loans/", json=sample_loan_data)
    
    # Modify sample data for a second loan
    sample_loan_data["customer_name"] = "Jane Smith"
    sample_loan_data["customer_id"] = "JS67890"
    sample_loan_data["loan_amount"] = 20000.0
    client.post("/loans/", json=sample_loan_data)
    
    # Get all loans
    response = client.get("/loans/")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 2
    assert len(data["items"]) == 2
    
    # Test pagination
    response = client.get("/loans/?skip=0&limit=1")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 2
    assert len(data["items"]) == 1
    
    # Test filtering
    response = client.get("/loans/?customer_name=Jane")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["customer_name"] == "Jane Smith"
    
    response = client.get("/loans/?min_amount=15000")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["loan_amount"] == 20000.0

# Test updating a loan
def test_update_loan(client, sample_loan_data):
    # First create a loan
    create_response = client.post("/loans/", json=sample_loan_data)
    created_loan = create_response.json()
    loan_id = created_loan["id"]
    
    # Update the loan
    update_data = {"loan_amount": 15000.0, "is_approved": True}
    response = client.put(f"/loans/{loan_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == loan_id
    assert data["loan_amount"] == 15000.0
    assert data["is_approved"] == True
    assert data["customer_name"] == sample_loan_data["customer_name"]  # Unchanged field

# Test deleting a loan
def test_delete_loan(client, sample_loan_data):
    # First create a loan
    create_response = client.post("/loans/", json=sample_loan_data)
    created_loan = create_response.json()
    loan_id = created_loan["id"]
    
    # Delete the loan
    response = client.delete(f"/loans/{loan_id}")
    assert response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/loans/{loan_id}")
    assert get_response.status_code == 404

# Test validation
def test_validation(client):
    # Test invalid loan amount
    invalid_data = {
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": -1000.0,  # Invalid: negative amount
        "interest_rate": 5.5,
        "loan_term_months": 24,
        "loan_start_date": datetime.now().isoformat(),
        "is_approved": False
    }
    response = client.post("/loans/", json=invalid_data)
    assert response.status_code == 422  # Unprocessable Entity
    
    # Test missing required field
    invalid_data = {
        "customer_name": "John Doe",
        # Missing customer_id
        "loan_amount": 10000.0,
        "interest_rate": 5.5,
        "loan_term_months": 24,
        "loan_start_date": datetime.now().isoformat(),
        "is_approved": False
    }
    response = client.post("/loans/", json=invalid_data)
    assert response.status_code == 422  # Unprocessable Entity

# Test loan_end_date calculation
def test_loan_end_date_calculation(client):
    # Create a loan with a specific start date
    start_date = datetime(2025, 1, 1)
    loan_term = 12  # 12 months
    
    loan_data = {
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": 10000.0,
        "interest_rate": 5.5,
        "loan_term_months": loan_term,
        "loan_start_date": start_date.isoformat(),
        "is_approved": False
    }
    
    response = client.post("/loans/", json=loan_data)
    assert response.status_code == 201
    data = response.json()
    
    # Verify loan_end_date is calculated correctly (start_date + loan_term_months)
    expected_end_date = datetime(2026, 1, 1).isoformat().replace('T00:00:00', 'T00:00:00.000000')
    assert data["loan_end_date"].startswith(expected_end_date.split('.')[0])  # Compare date part only
    
    # Create a loan with a different term
    loan_term = 24  # 24 months
    loan_data["loan_term_months"] = loan_term
    
    response = client.post("/loans/", json=loan_data)
    assert response.status_code == 201
    data = response.json()
    
    # Verify loan_end_date is calculated correctly for the new term
    expected_end_date = datetime(2027, 1, 1).isoformat().replace('T00:00:00', 'T00:00:00.000000')
    assert data["loan_end_date"].startswith(expected_end_date.split('.')[0])  # Compare date part only

# Test loan_end_date recalculation on update
def test_loan_end_date_recalculation(client):
    # Create a loan with initial values
    start_date = datetime(2025, 1, 1)
    loan_term = 12  # 12 months
    
    loan_data = {
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": 10000.0,
        "interest_rate": 5.5,
        "loan_term_months": loan_term,
        "loan_start_date": start_date.isoformat(),
        "is_approved": False
    }
    
    response = client.post("/loans/", json=loan_data)
    assert response.status_code == 201
    created_loan = response.json()
    loan_id = created_loan["id"]
    
    # Initial end date should be 2026-01-01
    initial_end_date = created_loan["loan_end_date"]
    
    # Test 1: Update loan_term_months
    update_data = {"loan_term_months": 24}  # Change from 12 to 24 months
    response = client.put(f"/loans/{loan_id}", json=update_data)
    assert response.status_code == 200
    updated_loan = response.json()
    
    # Verify loan_end_date is recalculated
    expected_end_date = datetime(2027, 1, 1).isoformat().replace('T00:00:00', 'T00:00:00.000000')
    assert updated_loan["loan_end_date"].startswith(expected_end_date.split('.')[0])
    assert updated_loan["loan_end_date"] != initial_end_date
    
    # Test 2: Update loan_start_date
    new_start_date = datetime(2025, 6, 1)  # Change to June 1, 2025
    update_data = {"loan_start_date": new_start_date.isoformat()}
    response = client.put(f"/loans/{loan_id}", json=update_data)
    assert response.status_code == 200
    updated_loan = response.json()
    
    # Verify loan_end_date is recalculated based on new start date
    expected_end_date = datetime(2027, 6, 1).isoformat().replace('T00:00:00', 'T00:00:00.000000')
    assert updated_loan["loan_end_date"].startswith(expected_end_date.split('.')[0])
    
    # Test 3: Update both loan_start_date and loan_term_months
    new_start_date = datetime(2025, 3, 1)  # March 1, 2025
    new_term = 36  # 36 months
    update_data = {
        "loan_start_date": new_start_date.isoformat(),
        "loan_term_months": new_term
    }
    response = client.put(f"/loans/{loan_id}", json=update_data)
    assert response.status_code == 200
    updated_loan = response.json()
    
    # Verify loan_end_date is recalculated based on both new values
    expected_end_date = datetime(2028, 3, 1).isoformat().replace('T00:00:00', 'T00:00:00.000000')
    assert updated_loan["loan_end_date"].startswith(expected_end_date.split('.')[0])

# Test error scenarios and edge cases
def test_error_scenarios(client):
    # Test 1: Invalid date relationship - attempt to set end_date before start_date
    # This should be caught by the validator in the update_loan function
    
    # First create a valid loan
    start_date = datetime(2025, 1, 1)
    loan_data = {
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": 10000.0,
        "interest_rate": 5.5,
        "loan_term_months": 12,
        "loan_start_date": start_date.isoformat(),
        "is_approved": False
    }
    
    response = client.post("/loans/", json=loan_data)
    assert response.status_code == 201
    created_loan = response.json()
    loan_id = created_loan["id"]
    
    # Now try to update with a start_date that would make end_date before start_date
    # We'll set a start date that's after the current end date
    current_end_date = datetime.fromisoformat(created_loan["loan_end_date"].replace('Z', '+00:00'))
    invalid_start_date = current_end_date + timedelta(days=30)  # 30 days after end date
    
    update_data = {"loan_start_date": invalid_start_date.isoformat()}
    response = client.put(f"/loans/{loan_id}", json=update_data)
    
    # Should get a 422 Unprocessable Entity error
    assert response.status_code == 422
    assert "loan end date must be after loan start date" in response.json()["detail"].lower()
    
    # Test 2: Very large loan amount
    large_loan_data = loan_data.copy()
    large_loan_data["loan_amount"] = 1000000000000.0  # 1 trillion
    
    response = client.post("/loans/", json=large_loan_data)
    # This should still work as we don't have an upper limit on loan_amount
    assert response.status_code == 201
    
    # Test 3: Very long loan term
    long_term_loan_data = loan_data.copy()
    long_term_loan_data["loan_term_months"] = 1200  # 100 years
    
    response = client.post("/loans/", json=long_term_loan_data)
    # This should still work as we don't have an upper limit on loan_term_months
    assert response.status_code == 201
    created_loan = response.json()
    
    # Verify the end date is calculated correctly (100 years from start date)
    expected_end_date = datetime(2125, 1, 1).isoformat().replace('T00:00:00', 'T00:00:00.000000')
    assert created_loan["loan_end_date"].startswith(expected_end_date.split('.')[0])
    
    # Test 4: Non-existent loan ID
    response = client.get("/loans/9999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()
    
    # Test 5: Invalid loan ID format
    response = client.get("/loans/invalid")
    assert response.status_code == 422  # Validation error

# Test sorting functionality
def test_sorting(client):
    # Create multiple loans with different values for sorting
    
    # Loan 1: Highest amount, earliest start date
    loan1_data = {
        "customer_name": "John Doe",
        "customer_id": "JD12345",
        "loan_amount": 30000.0,
        "interest_rate": 5.5,
        "loan_term_months": 24,
        "loan_start_date": datetime(2025, 1, 1).isoformat(),
        "is_approved": True
    }
    
    # Loan 2: Middle amount, middle start date
    loan2_data = {
        "customer_name": "Jane Smith",
        "customer_id": "JS67890",
        "loan_amount": 20000.0,
        "interest_rate": 4.5,
        "loan_term_months": 36,
        "loan_start_date": datetime(2025, 2, 1).isoformat(),
        "is_approved": False
    }
    
    # Loan 3: Lowest amount, latest start date
    loan3_data = {
        "customer_name": "Bob Johnson",
        "customer_id": "BJ54321",
        "loan_amount": 10000.0,
        "interest_rate": 3.5,
        "loan_term_months": 48,
        "loan_start_date": datetime(2025, 3, 1).isoformat(),
        "is_approved": True
    }
    
    # Create the loans
    client.post("/loans/", json=loan1_data)
    client.post("/loans/", json=loan2_data)
    client.post("/loans/", json=loan3_data)
    
    # Test 1: Sort by loan_amount ascending
    response = client.get("/loans/?sort_by=loan_amount&sort_order=asc")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    
    # Verify the order: lowest to highest amount
    amounts = [loan["loan_amount"] for loan in data["items"]]
    assert amounts == [10000.0, 20000.0, 30000.0]
    
    # Test 2: Sort by loan_amount descending
    response = client.get("/loans/?sort_by=loan_amount&sort_order=desc")
    assert response.status_code == 200
    data = response.json()
    
    # Verify the order: highest to lowest amount
    amounts = [loan["loan_amount"] for loan in data["items"]]
    assert amounts == [30000.0, 20000.0, 10000.0]
    
    # Test 3: Sort by customer_name ascending
    response = client.get("/loans/?sort_by=customer_name&sort_order=asc")
    assert response.status_code == 200
    data = response.json()
    
    # Verify the order: alphabetical by name
    names = [loan["customer_name"] for loan in data["items"]]
    assert names == ["Bob Johnson", "Jane Smith", "John Doe"]
    
    # Test 4: Sort by loan_start_date descending
    response = client.get("/loans/?sort_by=loan_start_date&sort_order=desc")
    assert response.status_code == 200
    data = response.json()
    
    # Verify the order: latest to earliest start date
    start_dates = [loan["loan_start_date"] for loan in data["items"]]
    # Extract just the date part for comparison
    date_parts = [date.split('T')[0] for date in start_dates]
    assert date_parts == ["2025-03-01", "2025-02-01", "2025-01-01"]
    
    # Test 5: Invalid sort field
    response = client.get("/loans/?sort_by=invalid_field")
    assert response.status_code == 400
    assert "invalid sort field" in response.json()["detail"].lower()