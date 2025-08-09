from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.database import engine, Base
from app.routers import loans

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Loan Management API",
    description="A REST API for managing loan transactions",
    version="1.0.0",
)

# Add CORS middleware
# Define allowed origins for CORS
allowed_origins = [
    "http://localhost:3000",       # React frontend
    "http://localhost:8080",       # Vue frontend
    "http://127.0.0.1:3000",       # React frontend alternative
    "http://127.0.0.1:8080",       # Vue frontend alternative
    "https://yourdomain.com",      # Production domain
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,  # Specific origins instead of wildcard
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Specific methods
    allow_headers=["Content-Type", "Authorization", "X-Requested-With"],  # Specific headers
)

# Include routers
app.include_router(loans.router)

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the Loan Management API. Visit /docs for documentation."}

# Exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    logging.info(f"HTTP exception: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request, exc):
    error_message = str(exc)
    logging.error(f"Database integrity error: {error_message}")
    
    # Provide more specific error messages based on the error
    if "UNIQUE constraint failed" in error_message:
        detail = "A record with the same unique fields already exists"
    elif "NOT NULL constraint failed" in error_message:
        detail = "Required fields are missing"
    elif "FOREIGN KEY constraint failed" in error_message:
        detail = "Referenced record does not exist"
    else:
        detail = "Database constraint violation"
    
    return JSONResponse(
        status_code=422,
        content={"detail": detail, "type": "integrity_error"},
    )

@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_error_handler(request, exc):
    error_message = str(exc)
    logging.error(f"Database error: {error_message}")
    
    return JSONResponse(
        status_code=500,
        content={"detail": "Database error occurred", "type": "database_error"},
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    error_message = str(exc)
    logging.error(f"Unexpected error: {error_message}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "type": "server_error"},
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)