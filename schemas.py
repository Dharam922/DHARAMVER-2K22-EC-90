# src/schemas.py
from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str

class RecognitionCreate(BaseModel):
    sender_id: int
    receiver_id: int
    credits: int
    message: Optional[str] = None

class EndorseCreate(BaseModel):
    endorser_id: int

class RedeemRequest(BaseModel):
    student_id: int
    credits: int

