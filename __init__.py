"""
Test Shop - A simple shop application with product categorization.
"""

from .product import Product, ProductCategory, ProductCatalog
from .product_detail import (
    view_product_detail,
    display_product_detail,
    get_related_products,
    list_all_products_summary,
    interactive_product_viewer
)

__version__ = "0.1.0"
__all__ = [
    "Product",
    "ProductCategory",
    "ProductCatalog",
    "view_product_detail",
    "display_product_detail",
    "get_related_products",
    "list_all_products_summary",
    "interactive_product_viewer"
]
