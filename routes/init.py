from .menu import router as menu_router
from .cart import router as cart_router
from .orders import router as orders_router
from .admin import router as admin_router

__all__ = ["menu_router", "cart_router", "orders_router", "admin_router"]