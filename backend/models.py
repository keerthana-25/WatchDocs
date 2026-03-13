from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base

class Site(Base):
    __tablename__ = "sites"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True)
    name = Column(String, index=True)
    last_checked = Column(DateTime, nullable=True)
    status = Column(String, default="active")
    latest_content_hash = Column(String, nullable=True)

class ChangeLog(Base):
    __tablename__ = "change_logs"

    id = Column(Integer, primary_key=True, index=True)
    site_id = Column(Integer, index=True)
    detected_at = Column(DateTime, default=func.now())
    summary = Column(String)
    change_type = Column(String)
