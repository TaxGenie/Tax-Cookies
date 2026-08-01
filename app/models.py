from sqlalchemy import Column, String, Date, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID
import uuid
from .database import Base

class Lead(Base):
    __tablename__ = "leads"
    lead_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    cin = Column(String(25), unique=True, nullable=True)
    company_name = Column(String(255), nullable=False)
    registration_date = Column(Date, nullable=True)
    state = Column(String(50), nullable=True)
    industry = Column(String(100), nullable=True)
    email = Column(String(255), nullable=True)
    director_name = Column(String(255), nullable=True)
    director_din = Column(String(50), nullable=True)
    address = Column(Text, nullable=True)
    status = Column(String(50), nullable=True)
