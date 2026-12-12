from pydantic import BaseModel, Field, ConfigDict

class ExpenseCreate(BaseModel):
    description: str
    expense: int= Field(description="Expense amount", gt=0)

class ExpenseResponse(ExpenseCreate):
    id : int

    model_config = ConfigDict(from_attributes=True)