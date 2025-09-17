from database import SessionLocal, engine
from models import Base, Ingredient, PizzaSize, DrinkPresentation, Pizza, Drink
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

db = SessionLocal()

def init_data():
    ingredients = [
        Ingredient(name="Queso extra", price=1.50),
        Ingredient(name="Pepperoni extra", price=2.00),
        Ingredient(name="Piña", price=1.00),
        Ingredient(name="Champiñones", price=1.50),
        Ingredient(name="Salsa de tomate", price=0.00),
        Ingredient(name="Mozzarella", price=0.00)
    ]
    
    for ingredient in ingredients:
        db.add(ingredient)
    
    sizes = [
        PizzaSize(name="personal", base_price=8.00),
        PizzaSize(name="mediana", base_price=12.00),
        PizzaSize(name="familiar", base_price=18.00)
    ]
    
    for size in sizes:
        db.add(size)
    
    presentations = [
        DrinkPresentation(name="lata", base_price=1.50),
        DrinkPresentation(name="botella", base_price=2.50),
        DrinkPresentation(name="litro", base_price=4.00)
    ]
    
    for presentation in presentations:
        db.add(presentation)
    
    db.commit()
    
    pizza1 = Pizza(
        name="Margarita",
        description="Pizza clásica con salsa de tomate y queso mozzarella",
        image_url=None
    )
    
    pizza2 = Pizza(
        name="Pepperoni", 
        description="Pizza con pepperoni y queso mozzarella",
        image_url=None
    )
    
    salsa_tomate = db.query(Ingredient).filter(Ingredient.name == "Salsa de tomate").first()
    mozzarella = db.query(Ingredient).filter(Ingredient.name == "Mozzarella").first()
    pepperoni = db.query(Ingredient).filter(Ingredient.name == "Pepperoni extra").first()
    
    pizza1.base_ingredients.append(salsa_tomate)
    pizza1.base_ingredients.append(mozzarella)
    
    pizza2.base_ingredients.append(salsa_tomate)
    pizza2.base_ingredients.append(mozzarella)
    pizza2.base_ingredients.append(pepperoni)
    
    personal = db.query(PizzaSize).filter(PizzaSize.name == "personal").first()
    mediana = db.query(PizzaSize).filter(PizzaSize.name == "mediana").first()
    familiar = db.query(PizzaSize).filter(PizzaSize.name == "familiar").first()
    
    for pizza in [pizza1, pizza2]:
        pizza.available_sizes.append(personal)
        pizza.available_sizes.append(mediana)
        pizza.available_sizes.append(familiar)
    
    db.add(pizza1)
    db.add(pizza2)
    
    drink1 = Drink(
        name="Coca-Cola",
        description="Refresco de cola",
        image_url=None
    )
    
    drink2 = Drink(
        name="Agua Mineral",
        description="Agua mineral natural",
        image_url=None
    )
    
    lata = db.query(DrinkPresentation).filter(DrinkPresentation.name == "lata").first()
    botella = db.query(DrinkPresentation).filter(DrinkPresentation.name == "botella").first()
    litro = db.query(DrinkPresentation).filter(DrinkPresentation.name == "litro").first()
    
    for drink in [drink1, drink2]:
        drink.available_presentations.append(lata)
        drink.available_presentations.append(botella)
        drink.available_presentations.append(litro)
    
    db.add(drink1)
    db.add(drink2)
    
    db.commit()
    print("Datos iniciales creados exitosamente!")

if __name__ == "__main__":
    init_data()