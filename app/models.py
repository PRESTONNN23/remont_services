from sqlalchemy import Column, Integer, String, Enum, ForeignKey, DateTime
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.sql import func
import enum

Base = declarative_base()

class StatusEnum(str, enum.Enum):
    new = "new"
    assigned = "assigned"
    in_progress = "in_progress"
    done = "done"
    canceled = "canceled"

class UserRole(str, enum.Enum):
    dispatcher = "dispatcher"
    master = "master"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    password = Column(String)
    role = Column(Enum(UserRole))

class Request(Base):
    __tablename__ = "requests"
    id = Column(Integer, primary_key=True)
    clientName = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    address = Column(String, nullable=False)
    problemText = Column(String, nullable=False)
    status = Column(Enum(StatusEnum), default=StatusEnum.new)
    assignedTo_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    assignedTo = relationship("User")
    createdAt = Column(DateTime(timezone=True), server_default=func.now())
    updatedAt = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())