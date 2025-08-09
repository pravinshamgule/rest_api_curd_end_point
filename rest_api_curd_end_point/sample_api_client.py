#!/usr/bin/env python3
"""
Sample API Client for Loan Management API

This script demonstrates how to interact with the Loan Management API
using Python's requests library. It performs the following operations:
1. Create a new loan
2. Retrieve the created loan
3. List all loans with filtering
4. Update the loan
5. Delete the loan

Usage:
    Make sure the API is running at http://127.0.0.1:8000 before executing this script.
    
    python sample_api_client.py
"""

import requests
import json
from datetime import datetime
import time

# API base URL
BASE_URL = "http://127.0.0.1:8000"

def print_response(response, operation):
    """Print formatted API response"""
    print(f"\n--- {operation} ---")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code != 204:  # No content
        try:
            print("Response:")
            print(json.dumps(response.json(), indent=2))
        except json.JSONDecodeError:
            print("Response (not JSON):", response.text)
    else:
        print("Response: No content (successful deletion)")

def main():
    """Main function demonstrating API usage"""
    print("Loan Management API Client Demo")
    print("===============================")
    
    # 1. Create a new loan
    print("\nCreating a new loan...")
    
    # Sample loan data
    loan_data = {
        "customer_name": "Jane Smith",
        "customer_id": "JS54321",
        "loan_amount": 25000,
        "interest_rate": 4.75,
        "loan_term_months": 36,
        "loan_start_date": datetime.now().isoformat(),
        "is_approved": False
    }
    
    create_response = requests.post(
        f"{BASE_URL}/loans/",
        headers={"Content-Type": "application/json"},
        json=loan_data
    )
    
    print_response(create_response, "Create Loan")
    
    if create_response.status_code != 201:
        print("Failed to create loan. Exiting.")
        return
    
    # Extract the loan ID from the response
    loan_id = create_response.json()["id"]
    print(f"\nCreated loan with ID: {loan_id}")
    
    # Wait a moment to ensure the loan is saved
    time.sleep(1)
    
    # 2. Get the created loan
    print("\nRetrieving the created loan...")
    get_response = requests.get(f"{BASE_URL}/loans/{loan_id}")
    print_response(get_response, "Get Loan")
    
    # 3. List all loans with filtering
    print("\nListing loans with filters...")
    filter_params = {
        "customer_name": "Jane",
        "min_amount": 20000
    }
    list_response = requests.get(f"{BASE_URL}/loans/", params=filter_params)
    print_response(list_response, "List Loans with Filters")
    
    # 4. Update the loan
    print("\nUpdating the loan...")
    update_data = {
        "loan_amount": 30000,
        "is_approved": True
    }
    update_response = requests.put(
        f"{BASE_URL}/loans/{loan_id}",
        headers={"Content-Type": "application/json"},
        json=update_data
    )
    print_response(update_response, "Update Loan")
    
    # 5. Delete the loan
    print("\nDeleting the loan...")
    delete_response = requests.delete(f"{BASE_URL}/loans/{loan_id}")
    print_response(delete_response, "Delete Loan")
    
    # 6. Verify deletion by trying to get the loan again
    print("\nVerifying deletion...")
    verify_response = requests.get(f"{BASE_URL}/loans/{loan_id}")
    print_response(verify_response, "Verify Deletion")
    
    print("\nAPI Client Demo completed!")

if __name__ == "__main__":
    main()