from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import Request, StatusEnum

def create_request(db: Session, request_data):
    req = Request(**request_data.dict())
    db.add(req)
    db.commit()
    db.refresh(req)
    return req

def take_request(db: Session, request_id: int, master_id: int):
    req = db.query(Request).filter(Request.id == request_id).with_for_update().first()
    if not req:
        raise HTTPException(404, "Request not found")
    if req.status != StatusEnum.assigned:
        raise HTTPException(409, "Request already taken or не assigned")
    req.status = StatusEnum.in_progress
    req.assignedTo_id = master_id
    db.commit()
    db.refresh(req)
    return req