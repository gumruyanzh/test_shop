# Test Shop

A simple shop application with product categorization for coffee and tea products.

## Features

- Product categorization (Coffee and Tea)
- Product catalog management
- Query products by category
- Type-safe product handling with Python dataclasses

## Installation

No external dependencies required. This project uses only Python standard library.

## Usage

### Basic Example

```python
from product import ProductCatalog, ProductCategory
from decimal import Decimal

# Create a catalog
catalog = ProductCatalog()

# Add products
catalog.add_product(
    name="Ethiopian Yirgacheffe",
    category=ProductCategory.COFFEE,
    price=Decimal("15.99"),
    description="Light roast with floral notes"
)

catalog.add_product(
    name="Green Tea",
    category=ProductCategory.TEA,
    price=Decimal("8.99"),
    description="Organic green tea"
)

# Get products by category
coffee_products = catalog.get_coffee_products()
tea_products = catalog.get_tea_products()
```

### Running Sample Data

```bash
python sample_data.py
```

This will display all sample coffee and tea products in the catalog.

## Testing

Run the unit tests:

```bash
python -m unittest test_product.py
```

Or run with verbose output:

```bash
python -m unittest test_product.py -v
```

## Project Structure

- `product.py` - Core product models and catalog functionality
- `sample_data.py` - Sample product data and demonstration
- `test_product.py` - Comprehensive unit tests
- `__init__.py` - Package initialization

## Issue Implementation

This implementation addresses Issue TS-4: Basic product categorization

### Implemented Features:
- Products are organized into COFFEE and TEA categories
- Easy filtering and retrieval by category
- Type-safe category handling with enums
- Comprehensive test coverage
- Clean, maintainable code structure

## API Reference

### ProductCategory

Enum for product categories:
- `ProductCategory.COFFEE` - Coffee products
- `ProductCategory.TEA` - Tea products

### Product

Dataclass representing a product with:
- `id`: Unique product identifier
- `name`: Product name
- `category`: ProductCategory enum
- `price`: Product price (Decimal)
- `description`: Optional product description

Methods:
- `is_coffee()`: Check if product is coffee
- `is_tea()`: Check if product is tea
- `get_category_display()`: Get formatted category name

### ProductCatalog

Manages the product catalog:

Methods:
- `add_product(name, category, price, description)`: Add a new product
- `get_products_by_category(category)`: Get products in a specific category
- `get_coffee_products()`: Get all coffee products
- `get_tea_products()`: Get all tea products
- `get_product_by_id(id)`: Get product by ID
- `get_all_products()`: Get all products
- `get_categories()`: Get all available categories