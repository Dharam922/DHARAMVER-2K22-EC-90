# src/sample_data.py
from sqlmodel import Session, select
from db import init_db, engine
import crud, models

def seed():
    init_db()
    with Session(engine) as session:
        if session.exec(select(models.Student)).first():
            print("Data already exists.")
            return
        s1 = crud.create_student(session, "Asha")
        s2 = crud.create_student(session, "Raj")
        s3 = crud.create_student(session, "Meena")
        print("Created sample students:", s1.id, s2.id, s3.id)

if __name__ == "__main__":
    seed()

