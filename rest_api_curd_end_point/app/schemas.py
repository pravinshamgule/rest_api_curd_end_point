from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, validator
from dateutil.relativedelta import relativedelta

class LoanBase(BaseModel):
    """Base Pydantic model for loan data"""
    customer_name: str = Field(..., min_length=1, max_length=100, description="Name of the customer")
    customer_id: str = Field(..., min_length=1, max_length=50, description="Unique identifier for the customer")
    loan_amount: float = Field(..., gt=0, description="Amount of the loan")
    interest_rate: float = Field(..., ge=0, lt=100, description="Annual interest rate as a percentage")
    loan_term_months: int = Field(..., gt=0, description="Duration of the loan in months")
    loan_start_date: datetime = Field(default_factory=datetime.now, description="Start date of the loan")
    loan_end_date: datetime = None  # Will be calculated by validator
    is_approved: bool = Field(default=False, description="Approval status of the loan")

    @validator('loan_end_date', always=True, pre=True)
    def set_loan_end_date(cls, v, values):
        """Calculate loan end date based on start date and term"""
        if 'loan_start_date' in values and 'loan_term_months' in values:
            calculated_end_date = values['loan_start_date'] + relativedelta(months=values['loan_term_months'])
            return calculated_end_date
        return v
    
    @validator('loan_end_date')
    def validate_end_date_after_start_date(cls, v, values):
        """Ensure loan_end_date is after loan_start_date"""
        if v and 'loan_start_date' in values and v <= values['loan_start_date']:
            raise ValueError("Loan end date must be after loan start date")
        return v

class LoanCreate(LoanBase):
    """Pydantic model for creating a new loan"""
    # loan_end_date is inherited from LoanBase and calculated by the validator

class LoanUpdate(BaseModel):
    """Pydantic model for updating an existing loan"""
    customer_name: Optional[str] = Field(None, min_length=1, max_length=100)
    customer_id: Optional[str] = Field(None, min_length=1, max_length=50)
    loan_amount: Optional[float] = Field(None, gt=0)
    interest_rate: Optional[float] = Field(None, ge=0, lt=100)
    loan_term_months: Optional[int] = Field(None, gt=0)
    loan_start_date: Optional[datetime] = None
    loan_end_date: Optional[datetime] = None
    is_approved: Optional[bool] = None

class LoanInDB(LoanBase):
    """Pydantic model for loan data from database"""
    id: int
    loan_end_date: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Loan(LoanInDB):
    """Pydantic model for loan response"""
    pass

class PaginatedLoans(BaseModel):
    """Pydantic model for paginated loan responses"""
    total: int
    page: int
    page_size: int
    items: List[Loan]