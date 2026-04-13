from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    username: str
    email: str
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class CalculationCreate(BaseModel):
    operation: str
    operand_a: float
    operand_b: float
    result: float
    user_id: int


class CalculationOut(BaseModel):
    id: int
    operation: str
    operand_a: float
    operand_b: float
    result: float
    timestamp: Optional[datetime] = None
    user_id: int

    model_config = {"from_attributes": True}


class CalculationWithUser(BaseModel):
    username: str
    operation: str
    operand_a: float
    operand_b: float
    result: float
