from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models
from ..schemas import TicketCreate, TicketRead

router = APIRouter()

@router.post("", response_model=TicketRead, status_code=201)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
    # basic dept check
    dept = db.query(models.Department).filter(models.Department.id == payload.departmentId).first()
    if not dept:
        raise HTTPException(status_code=400, detail="Invalid departmentId")

    t = models.Ticket(
        requester_email=payload.requesterEmail,
        requester_id=None,
        department_id=payload.departmentId,
        category=payload.category,
        subject=payload.subject,
        description=payload.description,
        status=models.TicketStatus.NEW,
        fields=payload.fields or {},
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(t)
    db.commit()
    db.refresh(t)
    return TicketRead(id=t.id, subject=t.subject, status=t.status, createdAt=t.created_at)

@router.get("")
def list_tickets(db: Session = Depends(get_db)):
    out = []
    for t in db.query(models.Ticket).order_by(models.Ticket.created_at.desc()).limit(50):
        out.append({"id": t.id, "subject": t.subject, "status": t.status, "createdAt": t.created_at.isoformat()})
    return out
