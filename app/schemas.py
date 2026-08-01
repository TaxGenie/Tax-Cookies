from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date
from uuid import UUID

class LeadBase(BaseModel):
    cin: Optional[str]
    company_name: str
    registration_date: Optional[date]
    state: Optional[str]
    industry: Optional[str]
    email: Optional[EmailStr]
    director_name: Optional[str]
    director_din: Optional[str]
    address: Optional[str]
    status: Optional[str]

class LeadCreate(LeadBase):
    pass

class Lead(LeadBase):
    lead_id: UUID

    class Config:
        orm_mode = True
