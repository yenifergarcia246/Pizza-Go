from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Table, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

pizza_extra_ingredients = Table(
    'pizza_extra_ingredients', Base.metadata,
    Column('pizza_id', Integer, ForeignKey('pizzas.id')),
    Column('ingredient_id', Integer, ForeignKey('ingredients.id'))
)

pizza_base_ingredients = Table(
    'pizza_base_ingredients', Base.metadata,
    Column('pizza_id', Integer, ForeignKey('pizzas.id')),
    Column('ingredient_id', Integer, ForeignKey('ingredients.id'))
)

pizza_available_sizes = Table(
    'pizza_available_sizes', Base.metadata,
    Column('pizza_id', Integer, ForeignKey('pizzas.id')),
    Column('size_id', Integer, ForeignKey('pizza_sizes.id'))
)

drink_available_presentations = Table(
    'drink_available_presentations', Base.metadata,
    Column('drink_id', Integer, ForeignKey('drinks.id')),
    Column('presentation_id', Integer, ForeignKey('drink_presentations.id'))
)

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    is_admin = Column(Boolean, default=False)

class Ingredient(Base):
    __tablename__ = "ingredients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)

class PizzaSize(Base):
    __tablename__ = "pizza_sizes"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)  
    base_price = Column(Float)

class DrinkPresentation(Base):
    __tablename__ = "drink_presentations"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True) 
    base_price = Column(Float)

class Pizza(Base):
    __tablename__ = "pizzas"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    image_url = Column(String, nullable=True)
    
    base_ingredients = relationship("Ingredient", secondary=pizza_base_ingredients)
    available_sizes = relationship("PizzaSize", secondary=pizza_available_sizes)

class Drink(Base):
    __tablename__ = "drinks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    image_url = Column(String, nullable=True)
    available_presentations = relationship("DrinkPresentation", secondary=drink_available_presentations)

class CartItem(Base):
    __tablename__ = "cart_items"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)  
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    type = Column(String)  
    item_id = Column(Integer)
    size_or_presentation = Column(String)
    quantity = Column(Integer, default=1)
    price = Column(Float)
    
    user = relationship("User")

class CartItemIngredient(Base):
    __tablename__ = "cart_item_ingredients"
    
    id = Column(Integer, primary_key=True, index=True)
    cart_item_id = Column(Integer, ForeignKey("cart_items.id"))
    ingredient_id = Column(Integer, ForeignKey("ingredients.id"))
    
    cart_item = relationship("CartItem", backref="extra_ingredients")
    ingredient = relationship("Ingredient")

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)  
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    total_price = Column(Float)
    order_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="pending")  
    
    user = relationship("User")
    items = relationship("OrderItem", backref="order")

class OrderItem(Base):
    __tablename__ = "order_items"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    type = Column(String)  # "pizza" or "drink"
    item_id = Column(Integer)
    size_or_presentation = Column(String)
    quantity = Column(Integer, default=1)
    price = Column(Float)

class OrderItemIngredient(Base):
    __tablename__ = "order_item_ingredients"
    
    id = Column(Integer, primary_key=True, index=True)
    order_item_id = Column(Integer, ForeignKey("order_items.id"))
    ingredient_id = Column(Integer, ForeignKey("ingredients.id"))
    ingredient_name = Column(String)
    ingredient_price = Column(Float)
    
    order_item = relationship("OrderItem", backref="extra_ingredients")