"""
Product module for the test shop.
Provides product categorization functionality for coffee and tea products.
"""

from enum import Enum
from dataclasses import dataclass
from typing import List, Optional
from decimal import Decimal


class ProductCategory(Enum):
    """Product categories available in the shop."""
    COFFEE = "coffee"
    TEA = "tea"

    @classmethod
    def from_string(cls, category: str) -> 'ProductCategory':
        """Convert string to ProductCategory enum."""
        category_lower = category.lower()
        for cat in cls:
            if cat.value == category_lower:
                return cat
        raise ValueError(f"Invalid category: {category}. Must be 'coffee' or 'tea'.")


@dataclass
class Product:
    """Represents a product in the shop."""
    id: int
    name: str
    category: ProductCategory
    price: Decimal
    description: Optional[str] = None

    def __post_init__(self):
        """Validate product data after initialization."""
        if not self.name:
            raise ValueError("Product name cannot be empty")
        if self.price < 0:
            raise ValueError("Product price cannot be negative")
        if not isinstance(self.category, ProductCategory):
            raise ValueError("Category must be a ProductCategory enum")

    def is_coffee(self) -> bool:
        """Check if the product is a coffee product."""
        return self.category == ProductCategory.COFFEE

    def is_tea(self) -> bool:
        """Check if the product is a tea product."""
        return self.category == ProductCategory.TEA

    def get_category_display(self) -> str:
        """Get human-readable category name."""
        return self.category.value.capitalize()


class ProductCatalog:
    """Manages the product catalog with categorization support."""

    def __init__(self):
        self.products: List[Product] = []
        self._next_id = 1

    def add_product(self, name: str, category: ProductCategory, price: Decimal,
                   description: Optional[str] = None) -> Product:
        """Add a new product to the catalog."""
        product = Product(
            id=self._next_id,
            name=name,
            category=category,
            price=price,
            description=description
        )
        self.products.append(product)
        self._next_id += 1
        return product

    def get_products_by_category(self, category: ProductCategory) -> List[Product]:
        """Get all products in a specific category."""
        return [p for p in self.products if p.category == category]

    def get_coffee_products(self) -> List[Product]:
        """Get all coffee products."""
        return self.get_products_by_category(ProductCategory.COFFEE)

    def get_tea_products(self) -> List[Product]:
        """Get all tea products."""
        return self.get_products_by_category(ProductCategory.TEA)

    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """Get a product by its ID."""
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def get_all_products(self) -> List[Product]:
        """Get all products in the catalog."""
        return self.products.copy()

    def get_categories(self) -> List[ProductCategory]:
        """Get all available product categories."""
        return list(ProductCategory)
