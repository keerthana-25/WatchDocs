from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models
import schemas
from database import SessionLocal, engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Site Sentinel API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/sites", response_model=schemas.Site)
def create_site(site: schemas.SiteCreate, db: Session = Depends(get_db)):
    db_site = db.query(models.Site).filter(models.Site.url == site.url).first()
    if db_site:
        raise HTTPException(status_code=400, detail="Site already registered")
    
    new_site = models.Site(url=site.url, name=site.name)
    db.add(new_site)
    db.commit()
    db.refresh(new_site)
    return new_site

@app.get("/api/sites", response_model=list[schemas.Site])
def read_sites(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    sites = db.query(models.Site).offset(skip).limit(limit).all()
    return sites

@app.get("/api/sites/{site_id}/changes", response_model=list[schemas.ChangeLog])
def read_changes(site_id: int, db: Session = Depends(get_db)):
    changes = db.query(models.ChangeLog).filter(models.ChangeLog.site_id == site_id).order_by(models.ChangeLog.detected_at.desc()).all()
    return changes

from pydantic import BaseModel
class ChatRequest(BaseModel):
    message: str

import services

@app.post("/api/sites/{site_id}/check")
async def trigger_check(site_id: int, db: Session = Depends(get_db)):
    site = db.query(models.Site).filter(models.Site.id == site_id).first()
    if not site:
        raise HTTPException(status_code=404, detail="Site not found")
    await services.check_site(db, site)
    return {"message": "Check completed"}

@app.post("/api/chat")
async def chat_with_assistant(req: ChatRequest):
    response = await services.ai_chat_response(req.message)
    return {"reply": response}

