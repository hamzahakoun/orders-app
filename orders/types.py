from pydantic import BaseModel,Field

class Product(BaseModel) : 
    identifier : str
    amount: int = Field(..., gt=0, description="amount must be greater than 0")

