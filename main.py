from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    if not db.query(models.Dish).first():
        dishes = [
            models.Dish(name="Pierogi Ruskie", description="Pyszne", price=25.0),
            models.Dish(name="Sernik", description="Słodki", price=15.0)
        ]
        db.add_all(dishes)
        db.commit()
    db.close()

@app.get("/api/menu")
def read_menu(db: Session = Depends(get_db)):
    return db.query(models.Dish).all()

@app.post("/api/reservations")
def create_res(reservation: schemas.ReservationCreate, db: Session = Depends(get_db)):
    db_res = models.Reservation(
        customer_name=reservation.customer_name,
        date=reservation.date,
        guests=reservation.guests
    )
    db.add(db_res)
    db.commit()
    db.refresh(db_res)
    return db_res