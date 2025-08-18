import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Enum, ForeignKey, JSON, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .database import Base

class UserRole(str):
    EMPLOYEE = "employee"
    AGENT = "agent"
    ADMIN = "admin"

class TicketStatus(str):
    NEW = "new"
    IN_PROGRESS = "in_progress"
    WAITING = "waiting_on_requester"
    RESOLVED = "resolved"
    CLOSED = "closed"

def uuid_pk():
    return str(uuid.uuid4())

class Department(Base):
    __tablename__ = "departments"
    id = Column(String, primary_key=True, default=uuid_pk)
    name = Column(String, unique=True, nullable=False)
    email = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=uuid_pk)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    role = Column(String, default=UserRole.EMPLOYEE)
    department_id = Column(String, ForeignKey("departments.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(String, primary_key=True, default=uuid_pk)
    requester_email = Column(String, nullable=False)
    requester_id = Column(String, ForeignKey("users.id"), nullable=True)
    department_id = Column(String, ForeignKey("departments.id"), nullable=False)
    category = Column(String, nullable=True)
    subject = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String, default=TicketStatus.NEW)
    fields = Column(JSON, nullable=True)  # structured form fields
    assignee_id = Column(String, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
