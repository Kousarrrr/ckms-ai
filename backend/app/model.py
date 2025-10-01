from sqlalchemy import Column, Integer, String, DateTime
from .db import Base
from datetime import datetime

class Key(Base):
    __tablename__ = "keys"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    value = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
