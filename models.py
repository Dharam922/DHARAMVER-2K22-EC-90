# src/models.py
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime

class Student(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    balance: int = 0
    total_received: int = 0
    monthly_sent: int = 0
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    recognitions_received: List["Recognition"] = Relationship(back_populates="receiver")
    recognitions_sent: List["Recognition"] = Relationship(back_populates="sender")
    endorsements: List["Endorsement"] = Relationship(back_populates="endorser")

class Recognition(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    sender_id: int = Field(foreign_key="student.id")
    receiver_id: int = Field(foreign_key="student.id")
    credits: int
    message: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    sender: Optional[Student] = Relationship(back_populates="recognitions_sent")
    receiver: Optional[Student] = Relationship(back_populates="recognitions_received")
    endorsements: List["Endorsement"] = Relationship(back_populates="recognition")

class Endorsement(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    recognition_id: int = Field(foreign_key="recognition.id")
    endorser_id: int = Field(foreign_key="student.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    recognition: Optional[Recognition] = Relationship(back_populates="endorsements")
    endorser: Optional[Student] = Relationship(back_populates="endorsements")
