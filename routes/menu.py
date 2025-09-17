from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from crud import get_pizzas, get_drinks, get_ingredients, get_pizza_sizes, get_drink_presentations
from schemas import Pizza, Drink, Ingredient, PizzaSize, DrinkPresentation

router = APIRouter(prefix="/menu", tags=["menu"])

@router.get("/pizzas", response_model=list[Pizza])
def read_pizzas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    pizzas = get_pizzas(db, skip=skip, limit=limit)
    return pizzas

@router.get("/drinks", response_model=list[Drink])
def read_drinks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    drinks = get_drinks(db, skip=skip, limit=limit)
    return drinks

@router.get("/ingredients", response_model=list[Ingredient])
def read_ingredients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    ingredients = get_ingredients(db, skip=skip, limit=limit)
    return ingredients

@router.get("/sizes", response_model=list[PizzaSize])
def read_sizes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    sizes = get_pizza_sizes(db, skip=skip, limit=limit)
    return sizes

@router.get("/presentations", response_model=list[DrinkPresentation])
def read_presentations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    presentations = get_drink_presentations(db, skip=skip, limit=limit)
    return presentations