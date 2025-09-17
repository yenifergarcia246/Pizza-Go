from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from database import get_db
from crud import create_order, get_orders
from schemas import Order
import uuid

router = APIRouter(prefix="/orders", tags=["orders"])

def get_session_id(x_session_id: str = Header(None)):
    if not x_session_id:
        return str(uuid.uuid4())
    return x_session_id

@router.post("", response_model=Order)
def create_new_order(
    db: Session = Depends(get_db),
    session_id: str = Depends(get_session_id),
    x_user_id: str = Header(None)
):
    user_id = int(x_user_id) if x_user_id else None
    order = create_order(db, session_id, user_id)
    if not order:
        raise HTTPException(status_code=400, detail="No hay items en el carrito")
    return order

@router.get("", response_model=list[Order])
def read_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    session_id: str = Depends(get_session_id),
    x_user_id: str = Header(None)
):
    user_id = int(x_user_id) if x_user_id else None
    orders = get_orders(db, session_id, user_id, skip=skip, limit=limit)
    return orders