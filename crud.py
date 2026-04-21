from sqlalchemy.orm import Session
from . import models, schemas

def get_dishes(db: Session):
    return db.query(models.Dish).all()

def create_reservation(db: Session, reservation: schemas.ReservationCreate):
    db_reservation = models.Reservation(
        customer_name=reservation.customer_name,
        date=reservation.date,
        guests=reservation.guests
    )
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    return db_reservation