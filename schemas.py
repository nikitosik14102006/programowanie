from pydantic import BaseModel


class DishBase(BaseModel):
    name: str
    description: str
    price: float

class DishCreate(DishBase):
    pass

class Dish(DishBase):
    id: int
    class Config:
        orm_mode = True


class ReservationBase(BaseModel):
    customer_name: str
    date: str
    guests: int

class ReservationCreate(ReservationBase):
    pass

class Reservation(ReservationBase):
    id: int
    class Config:
        orm_mode = True