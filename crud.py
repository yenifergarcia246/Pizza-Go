from typing import Optional
from sqlalchemy.orm import Session
from models import User, Ingredient, PizzaSize, DrinkPresentation, Pizza, Drink, CartItem, CartItemIngredient, Order, OrderItem, OrderItemIngredient
from schemas import UserCreate, IngredientCreate, PizzaSizeCreate, DrinkPresentationCreate, PizzaCreate, DrinkCreate, CartItemCreate
import hashlib

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def create_user(db: Session, user: UserCreate):
    hashed_password = hashlib.sha256(user.password.encode()).hexdigest()
    db_user = User(username=user.username, password=hashed_password, is_admin=user.is_admin)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_ingredients(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Ingredient).offset(skip).limit(limit).all()

def create_ingredient(db: Session, ingredient: IngredientCreate):
    db_ingredient = Ingredient(**ingredient.model_dump())
    db.add(db_ingredient)
    db.commit()
    db.refresh(db_ingredient)
    return db_ingredient

def get_pizza_sizes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PizzaSize).offset(skip).limit(limit).all()

def create_pizza_size(db: Session, pizza_size: PizzaSizeCreate):
    db_pizza_size = PizzaSize(**pizza_size.model_dump())
    db.add(db_pizza_size)
    db.commit()
    db.refresh(db_pizza_size)
    return db_pizza_size

def get_drink_presentations(db: Session, skip: int = 0, limit: int = 100):
    return db.query(DrinkPresentation).offset(skip).limit(limit).all()

def create_drink_presentation(db: Session, drink_presentation: DrinkPresentationCreate):
    db_drink_presentation = DrinkPresentation(**drink_presentation.model_dump())
    db.add(db_drink_presentation)
    db.commit()
    db.refresh(db_drink_presentation)
    return db_drink_presentation

def get_pizzas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Pizza).offset(skip).limit(limit).all()

def create_pizza(db: Session, pizza: PizzaCreate):
    db_pizza = Pizza(
        name=pizza.name,
        description=pizza.description,
        image_url=pizza.image_url
    )
    
    for ingredient_id in pizza.base_ingredient_ids:
        ingredient = db.query(Ingredient).filter(Ingredient.id == ingredient_id).first()
        if ingredient:
            db_pizza.base_ingredients.append(ingredient)
    
    for size_id in pizza.available_size_ids:
        size = db.query(PizzaSize).filter(PizzaSize.id == size_id).first()
        if size:
            db_pizza.available_sizes.append(size)
    
    db.add(db_pizza)
    db.commit()
    db.refresh(db_pizza)
    return db_pizza

def get_drinks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Drink).offset(skip).limit(limit).all()

def create_drink(db: Session, drink: DrinkCreate):
    db_drink = Drink(
        name=drink.name,
        description=drink.description,
        image_url=drink.image_url
    )
    
    for presentation_id in drink.available_presentation_ids:
        presentation = db.query(DrinkPresentation).filter(DrinkPresentation.id == presentation_id).first()
        if presentation:
            db_drink.available_presentations.append(presentation)
    
    db.add(db_drink)
    db.commit()
    db.refresh(db_drink)
    return db_drink

def get_cart_items(db: Session, session_id: str, user_id: Optional[int] = None):
    if user_id:
        return db.query(CartItem).filter(CartItem.user_id == user_id).all()
    else:
        return db.query(CartItem).filter(CartItem.session_id == session_id).all()

def add_to_cart(db: Session, cart_item: CartItemCreate, session_id: str, user_id: Optional[int] = None):
    price = 0
    
    if cart_item.type == "pizza":
        size = db.query(PizzaSize).filter(PizzaSize.name == cart_item.size_or_presentation).first()
        if not size:
            return None
        price = size.base_price
        
        for ing_id in cart_item.extra_ingredient_ids:
            ingredient = db.query(Ingredient).filter(Ingredient.id == ing_id).first()
            if ingredient:
                price += ingredient.price
    
    elif cart_item.type == "drink":
        presentation = db.query(DrinkPresentation).filter(DrinkPresentation.name == cart_item.size_or_presentation).first()
        if not presentation:
            return None
        price = presentation.base_price
    
    db_cart_item = CartItem(
        session_id=session_id,
        user_id=user_id,
        type=cart_item.type,
        item_id=cart_item.item_id,
        size_or_presentation=cart_item.size_or_presentation,
        quantity=cart_item.quantity,
        price=price * cart_item.quantity
    )
    
    db.add(db_cart_item)
    db.commit()
    db.refresh(db_cart_item)
    
    if cart_item.type == "pizza" and cart_item.extra_ingredient_ids:
        for ing_id in cart_item.extra_ingredient_ids:
            ingredient = db.query(Ingredient).filter(Ingredient.id == ing_id).first()
            if ingredient:
                db_cart_ingredient = CartItemIngredient(
                    cart_item_id=db_cart_item.id,
                    ingredient_id=ing_id
                )
                db.add(db_cart_ingredient)
    
    db.commit()
    return db_cart_item

def remove_from_cart(db: Session, cart_item_id: int, session_id: str, user_id: Optional[int] = None):
    if user_id:
        cart_item = db.query(CartItem).filter(CartItem.id == cart_item_id, CartItem.user_id == user_id).first()
    else:
        cart_item = db.query(CartItem).filter(CartItem.id == cart_item_id, CartItem.session_id == session_id).first()
    
    if cart_item:
        db.delete(cart_item)
        db.commit()
        return True
    return False

def clear_cart(db: Session, session_id: str, user_id: Optional[int] = None):
    if user_id:
        cart_items = db.query(CartItem).filter(CartItem.user_id == user_id).all()
    else:
        cart_items = db.query(CartItem).filter(CartItem.session_id == session_id).all()
    
    for item in cart_items:
        db.delete(item)
    db.commit()
    return True

def create_order(db: Session, session_id: str, user_id: Optional[int] = None):
    cart_items = get_cart_items(db, session_id, user_id)
    if not cart_items:
        return None
    
    total_price = sum(item.price for item in cart_items)
    
    db_order = Order(
        session_id=session_id,
        user_id=user_id,
        total_price=total_price,
        status="confirmed"
    )
    
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    for cart_item in cart_items:
        db_order_item = OrderItem(
            order_id=db_order.id,
            type=cart_item.type,
            item_id=cart_item.item_id,
            size_or_presentation=cart_item.size_or_presentation,
            quantity=cart_item.quantity,
            price=cart_item.price
        )
        
        db.add(db_order_item)
        db.commit()
        db.refresh(db_order_item)
        
        if cart_item.type == "pizza":
            for cart_ingredient in cart_item.extra_ingredients:
                db_order_ingredient = OrderItemIngredient(
                    order_item_id=db_order_item.id,
                    ingredient_id=cart_ingredient.ingredient_id,
                    ingredient_name=cart_ingredient.ingredient.name,
                    ingredient_price=cart_ingredient.ingredient.price
                )
                db.add(db_order_ingredient)
    
    db.commit()
    
    # Vaciar carrito
    clear_cart(db, session_id, user_id)
    
    return db_order

def get_orders(db: Session, session_id: str, user_id: Optional[int] = None, skip: int = 0, limit: int = 100):
    if user_id:
        return db.query(Order).filter(Order.user_id == user_id).offset(skip).limit(limit).all()
    else:
        return db.query(Order).filter(Order.session_id == session_id).offset(skip).limit(limit).all()