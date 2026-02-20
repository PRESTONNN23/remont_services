from pydantic import BaseModel
from typing import Optional
from enum import Enum

class StatusEnum(str, Enum):
    new = "new"
    assigned = "assigned"
    in_progress = "in_progress"
    done = "done"
    canceled = "canceled"

class RequestCreate(BaseModel):
    clientName: str
    phone: str
    address: str
    problemText: str

class RequestOut(RequestCreate):
    id: int
    status: StatusEnum
    assignedTo_id: Optional[int]