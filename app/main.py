from fastapi import FastAPI, Depends, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from . import crud, schemas, models
import os

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def index(request: Request, db: Session = Depends(get_db)):
    leads = crud.get_leads(db)
    return templates.TemplateResponse("index.html", {"request": request, "leads": leads})

@app.post("/api/v1/leads", response_model=schemas.Lead)
def create_lead(payload: schemas.LeadCreate, db: Session = Depends(get_db)):
    return crud.create_lead(db, payload)

@app.get("/api/v1/leads")
def api_get_leads(db: Session = Depends(get_db)):
    return crud.get_leads(db)
