from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class SiteBase(BaseModel):
    url: str
    name: str

class SiteCreate(SiteBase):
    pass

class Site(SiteBase):
    id: int
    last_checked: Optional[datetime] = None
    status: str
    latest_content_hash: Optional[str] = None

    class Config:
        from_attributes = True

class ChangeLogBase(BaseModel):
    summary: str
    change_type: str

class ChangeLog(ChangeLogBase):
    id: int
    site_id: int
    detected_at: datetime

    class Config:
        from_attributes = True
