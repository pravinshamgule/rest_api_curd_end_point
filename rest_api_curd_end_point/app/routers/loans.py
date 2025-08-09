from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.loan import Loan as LoanModel
from app.schemas import Loan, LoanCreate, LoanUpdate, PaginatedLoans
from app.auth import get_api_key

router = APIRouter(
    prefix="/loans",
    tags=["loans"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=Loan, status_code=status.HTTP_201_CREATED)
def create_loan(
    loan: LoanCreate, 
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """
    Create a new loan transaction
    """
    db_loan = LoanModel(**loan.dict())
    db.add(db_loan)
    db.commit()
    db.refresh(db_loan)
    return db_loan

@router.get("/{loan_id}", response_model=Loan)
def read_loan(loan_id: int, db: Session = Depends(get_db)):
    """
    Get a specific loan by ID
    """
    db_loan = db.query(LoanModel).filter(LoanModel.id == loan_id).first()
    if db_loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    return db_loan

@router.get("/", response_model=PaginatedLoans)
def read_loans(
    skip: int = Query(0, ge=0, description="Number of loans to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of loans to return"),
    customer_name: Optional[str] = Query(None, description="Filter by customer name"),
    customer_id: Optional[str] = Query(None, description="Filter by customer ID"),
    min_amount: Optional[float] = Query(None, ge=0, description="Minimum loan amount"),
    max_amount: Optional[float] = Query(None, gt=0, description="Maximum loan amount"),
    is_approved: Optional[bool] = Query(None, description="Filter by approval status"),
    sort_by: Optional[str] = Query(None, description="Field to sort by (e.g., loan_amount, customer_name, loan_start_date)"),
    sort_order: Optional[str] = Query("asc", description="Sort order (asc or desc)"),
    db: Session = Depends(get_db)
):
    """
    Get all loans with filtering, sorting, and pagination
    """
    query = db.query(LoanModel)
    
    # Apply filters if provided
    if customer_name:
        query = query.filter(LoanModel.customer_name.ilike(f"%{customer_name}%"))
    if customer_id:
        query = query.filter(LoanModel.customer_id == customer_id)
    if min_amount is not None:
        query = query.filter(LoanModel.loan_amount >= min_amount)
    if max_amount is not None:
        query = query.filter(LoanModel.loan_amount <= max_amount)
    if is_approved is not None:
        query = query.filter(LoanModel.is_approved == is_approved)
    
    # Apply sorting if provided
    if sort_by:
        # Validate sort_by field exists in model
        if hasattr(LoanModel, sort_by):
            # Get the model attribute to sort by
            sort_attr = getattr(LoanModel, sort_by)
            
            # Apply sort order
            if sort_order.lower() == "desc":
                query = query.order_by(sort_attr.desc())
            else:
                query = query.order_by(sort_attr.asc())
        else:
            # If invalid sort field, raise an error
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid sort field: {sort_by}"
            )
    
    # Get total count for pagination
    total = query.count()
    
    # Apply pagination
    loans = query.offset(skip).limit(limit).all()
    
    return {
        "total": total,
        "page": skip // limit + 1 if limit > 0 else 1,
        "page_size": limit,
        "items": loans
    }

@router.put("/{loan_id}", response_model=Loan)
def update_loan(
    loan_id: int, 
    loan: LoanUpdate, 
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """
    Update a loan
    """
    db_loan = db.query(LoanModel).filter(LoanModel.id == loan_id).first()
    if db_loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    
    # Update only the fields that are provided
    update_data = loan.dict(exclude_unset=True)
    
    # Check if loan_start_date or loan_term_months is being updated
    update_start_date = 'loan_start_date' in update_data
    update_term_months = 'loan_term_months' in update_data
    
    # Apply updates
    for key, value in update_data.items():
        setattr(db_loan, key, value)
    
    # Recalculate loan_end_date if loan_start_date or loan_term_months was updated
    if update_start_date or update_term_months:
        from dateutil.relativedelta import relativedelta
        db_loan.loan_end_date = db_loan.loan_start_date + relativedelta(months=db_loan.loan_term_months)
    
    # Validate that loan_end_date is after loan_start_date
    if db_loan.loan_end_date <= db_loan.loan_start_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Loan end date must be after loan start date"
        )
    
    db.commit()
    db.refresh(db_loan)
    return db_loan

@router.delete("/{loan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_loan(
    loan_id: int, 
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """
    Delete a loan
    """
    db_loan = db.query(LoanModel).filter(LoanModel.id == loan_id).first()
    if db_loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    
    db.delete(db_loan)
    db.commit()
    return None