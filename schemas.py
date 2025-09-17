from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class IngredientBase(BaseModel):
    name: str
    price: float

class IngredientCreate(IngredientBase):
    pass

class Ingredient(IngredientBase):
    id: int
    
    class Config:
        from_attributes = True

class PizzaSizeBase(BaseModel):
    name: str
    base_price: float

class PizzaSizeCreate(PizzaSizeBase):
    pass

class PizzaSize(PizzaSizeBase):
    id: int
    
    class Config:
        from_attributes = True

class DrinkPresentationBase(BaseModel):
    name: str
    base_price: float

class DrinkPresentationCreate(DrinkPresentationBase):
    pass

class DrinkPresentation(DrinkPresentationBase):
    id: int
    
    class Config:
        from_attributes = True

class PizzaBase(BaseModel):
    name: str
    description: str
    image_url: Optional[str] = None

class PizzaCreate(PizzaBase):
    base_ingredient_ids: List[int]
    available_size_ids: List[int]

class Pizza(PizzaBase):
    id: int
    base_ingredients: List[Ingredient]
    available_sizes: List[PizzaSize]
    
    class Config:
        from_attributes = True

class DrinkBase(BaseModel):
    name: str
    description: str
    image_url: Optional[str] = None

class DrinkCreate(DrinkBase):
    available_presentation_ids: List[int]

class Drink(DrinkBase):
    id: int
    available_presentations: List[DrinkPresentation]
    
    class Config:
        from_attributes = True

class CartItemBase(BaseModel):
    type: str  
    item_id: int
    size_or_presentation: str
    quantity: int = 1
    extra_ingredient_ids: Optional[List[int]] = []

class CartItemCreate(CartItemBase):
    pass

class CartItem(CartItemBase):
    id: int
    price: float
    session_id: Optional[str] = None
    user_id: Optional[int] = None
    
    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    pass

class OrderCreate(OrderBase):
    pass

class OrderItemIngredient(BaseModel):
    name: str
    price: float
    
    class Config:
        from_attributes = True

class OrderItem(BaseModel):
    type: str
    item_id: int
    size_or_presentation: str
    quantity: int
    price: float
    extra_ingredients: List[OrderItemIngredient] = []
    
    class Config:
        from_attributes = True

class Order(OrderBase):
    id: int
    session_id: Optional[str] = None
    user_id: Optional[int] = None
    total_price: float
    order_date: datetime
    status: str
    items: List[OrderItem] = []
    
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str
    is_admin: bool = False

class User(UserBase):
    id: int
    is_admin: bool
    
    class Config:
        from_attributes = True