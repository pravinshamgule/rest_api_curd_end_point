from fastapi import Depends, HTTPException, Security, status
from fastapi.security.api_key import APIKeyHeader
import secrets
from typing import Optional

# In a real application, these would be stored securely (e.g., environment variables)
# and would be more complex (e.g., hashed)
API_KEYS = {
    "test-api-key": "test-user",  # For testing
    "your-api-key-here": "admin",  # Example admin key
}

# Define the API key header
API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

async def get_api_key(
    api_key_header: Optional[str] = Security(API_KEY_HEADER),
) -> str:
    """
    Validate the API key from the request header.
    
    Args:
        api_key_header: The API key from the X-API-Key header
        
    Returns:
        The username associated with the API key
        
    Raises:
        HTTPException: If the API key is invalid or missing
    """
    if api_key_header in API_KEYS:
        return API_KEYS[api_key_header]
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing API Key",
        headers={"WWW-Authenticate": "ApiKey"},
    )

def generate_api_key() -> str:
    """
    Generate a secure random API key.
    
    Returns:
        A secure random API key
    """
    return secrets.token_urlsafe(32)