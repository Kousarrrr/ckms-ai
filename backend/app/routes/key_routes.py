from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models import Key
from ..db import get_db

router = APIRouter()

@router.post("/create")
def create_key(name: str, value: str, db: Session = Depends(get_db)):
    existing = db.query(Key).filter(Key.name == name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Key already exists")
    key = Key(name=name, value=value)
    db.add(key)
    db.commit()
    db.refresh(key)
    return {"id": key.id, "name": key.name}

@router.get("/")
def list_keys(db: Session = Depends(get_db)):
    keys = db.query(Key).all()
    return [{"id": k.id, "name": k.name, "value": k.value} for k in keys]
