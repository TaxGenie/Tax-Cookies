from sqlalchemy.orm import Session
from . import models, schemas
from typing import List

def get_leads(db: Session, skip: int = 0, limit: int = 100) -> List[models.Lead]:
    return db.query(models.Lead).offset(skip).limit(limit).all()

def create_lead(db: Session, lead: schemas.LeadCreate) -> models.Lead:
    db_obj = models.Lead(**lead.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
