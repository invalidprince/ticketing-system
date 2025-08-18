from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, EmailStr

class TicketCreate(BaseModel):
    requesterEmail: EmailStr
    departmentId: str
    category: Optional[str] = None
    subject: str
    description: Optional[str] = None
    fields: Optional[Dict[str, Any]] = None

class TicketRead(BaseModel):
    id: str
    subject: str
    status: str
    createdAt: datetime
    class Config:
        from_attributes = True
        json_encoders = {datetime: lambda v: v.isoformat()}
