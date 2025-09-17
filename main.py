from fastapi import FastAPI
from database import engine, Base
from routes import menu, cart, orders, admin

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Pizza Go API",
    description="API para la aplicación móvil de venta de pizzas Pizza Go",
    version="1.0.0"
)


app.include_router(menu.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(admin.router)

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Pizza Go"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)