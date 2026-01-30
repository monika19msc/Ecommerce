"""
Data Access Layer - Repositories Package

CHG: Repository classes for database access operations
All repositories include CHG annotations, error handling, and NFR-compliant logging.
"""

from .users_repository import UErRepository
from .products_repository import ProductRepository
from .categories_repository import CategorieRepository
from .warehouses_repository import WarehouERepository
from .inventory_repository import InventoryRepository
from .orders_repository import OrderRepository
from .order_items_repository import OrderItemRepository
from .payments_repository import PaymentRepository
from .subscriptions_repository import UbCriptionRepository
from .coupons_repository import CouponRepository
from .carts_repository import CartRepository
from .cart_items_repository import CartItemRepository
from .dsar_requests_repository import DArRequeTRepository

__all__ = [
    "UErRepository",
    "ProductRepository",
    "CategorieRepository",
    "WarehouERepository",
    "InventoryRepository",
    "OrderRepository",
    "OrderItemRepository",
    "PaymentRepository",
    "UbCriptionRepository",
    "CouponRepository",
    "CartRepository",
    "CartItemRepository",
    "DArRequeTRepository",
]
