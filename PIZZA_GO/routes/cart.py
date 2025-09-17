from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from database import get_db
from crud import get_cart_items, add_to_cart, remove_from_cart
from schemas import CartItem, CartItemCreate
import uuid

router = APIRouter(prefix="/cart", tags=["cart"])

def get_session_id(x_session_id: str = Header(None)):
    if not x_session_id:
        # Generar un nuevo ID de sesión si no existe
        return str(uuid.uuid4())
    return x_session_id

@router.get("", response_model=list[CartItem])
def read_cart_items(
    db: Session = Depends(get_db),
    session_id: str = Depends(get_session_id),
    x_user_id: str = Header(None)
):
    user_id = int(x_user_id) if x_user_id else None
    cart_items = get_cart_items(db, session_id, user_id)
    return cart_items

@router.post("", response_model=CartItem)
def add_item_to_cart(
    cart_item: CartItemCreate,
    db: Session = Depends(get_db),
    session_id: str = Depends(get_session_id),
    x_user_id: str = Header(None)
):
    user_id = int(x_user_id) if x_user_id else None
    db_cart_item = add_to_cart(db, cart_item, session_id, user_id)
    if not db_cart_item:
        raise HTTPException(status_code=400, detail="Error al agregar item al carrito")
    return db_cart_item

@router.delete("/{cart_item_id}")
def remove_item_from_cart(
    cart_item_id: int,
    db: Session = Depends(get_db),
    session_id: str = Depends(get_session_id),
    x_user_id: str = Header(None)
):
    user_id = int(x_user_id) if x_user_id else None
    success = remove_from_cart(db, cart_item_id, session_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item no encontrado en el carrito")
    return {"message": "Item eliminado del carrito"}