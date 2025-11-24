from pydantic import BaseModel, Field
from typing import Optional
from datetime import date


class ContractCreate(BaseModel):
    user_id: int
    client_name: str = Field(..., max_length=250)
    contract_number: Optional[str] = Field(None, max_length=50)
    date_of_conclusion: date
    payment_method: Optional[str] = Field(None, max_length=50)
    payment_date: date
    payment_reminder: Optional[str] = Field(None, max_length=15)
    contract_end_date: Optional[date] = None
    subject_area: Optional[str] = Field(None, max_length=255)


class ContractResponse(BaseModel):
    id: int
    user_id: int
    client_name: str
    contract_number: Optional[str]
    date_of_conclusion: date
    payment_method: Optional[str]
    payment_date: date
    payment_reminder: Optional[str]
    contract_end_date: Optional[date]
    subject_area: Optional[str]

    class Config:
        orm_mode = True
