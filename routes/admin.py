from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from crud import (
    create_ingredient, create_pizza_size, create_drink_presentation,
    create_pizza, create_drink, create_user
)
from schemas import (
    IngredientCreate, PizzaSizeCreate, DrinkPresentationCreate,
    PizzaCreate, DrinkCreate, UserCreate, Ingredient, PizzaSize,
    DrinkPresentation, Pizza, Drink, User
)

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/ingredients", response_model=Ingredient)
def create_new_ingredient(ingredient: IngredientCreate, db: Session = Depends(get_db)):
    return create_ingredient(db, ingredient)

@router.post("/sizes", response_model=PizzaSize)
def create_new_pizza_size(pizza_size: PizzaSizeCreate, db: Session = Depends(get_db)):
    return create_pizza_size(db, pizza_size)

@router.post("/presentations", response_model=DrinkPresentation)
def create_new_drink_presentation(drink_presentation: DrinkPresentationCreate, db: Session = Depends(get_db)):
    return create_drink_presentation(db, drink_presentation)

@router.post("/pizzas", response_model=Pizza)
def create_new_pizza(pizza: PizzaCreate, db: Session = Depends(get_db)):
    return create_pizza(db, pizza)

@router.post("/drinks", response_model=Drink)
def create_new_drink(drink: DrinkCreate, db: Session = Depends(get_db)):
    return create_drink(db, drink)

@router.post("/users", response_model=User)
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user)