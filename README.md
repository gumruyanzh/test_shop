# Test Shop

A simple shop application with product categorization for coffee and tea products.

## Features

- Product categorization (Coffee and Tea)
- Product catalog management
- Query products by category
- **View detailed product information** (NEW)
- **Interactive product detail viewer** (NEW)
- **Related products suggestions** (NEW)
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

### Viewing Product Details (NEW)

Run the interactive product detail viewer:

```bash
python product_detail.py
```

This will launch an interactive CLI where you can:
- List all products with their IDs
- View detailed information for any product by ID
- See related products from the same category

You can also use the product detail functionality programmatically:

```python
from product import ProductCatalog, ProductCategory
from product_detail import view_product_detail, get_related_products
from sample_data import load_sample_products
from decimal import Decimal

# Create and load catalog
catalog = ProductCatalog()
load_sample_products(catalog)

# View detailed information for product ID 1
view_product_detail(catalog, product_id=1)

# Get related products for a product
related = get_related_products(catalog, product_id=1, limit=3)
for product in related:
    print(f"{product.name} - ${product.price}")
```

## Testing

Run all unit tests:

```bash
python -m unittest test_product.py
python -m unittest test_product_detail.py
```

Or run with verbose output:

```bash
python -m unittest test_product.py -v
python -m unittest test_product_detail.py -v
```

Run all tests together:

```bash
python -m unittest discover -v
```

## Project Structure

- `product.py` - Core product models and catalog functionality
- `product_detail.py` - Product detail view functionality (NEW)
- `sample_data.py` - Sample product data and demonstration
- `test_product.py` - Unit tests for core functionality
- `test_product_detail.py` - Unit tests for detail view functionality (NEW)
- `__init__.py` - Package initialization

## Issue Implementation

### TS-4: Basic product categorization
- Products are organized into COFFEE and TEA categories
- Easy filtering and retrieval by category
- Type-safe category handling with enums

### TS-3: View detailed product information (NEW)
- Click/select a product to view detailed information
- Display product ID, name, category, price, and description
- Show related products from the same category
- Interactive CLI for browsing product details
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

### Product Detail Functions (NEW)

#### view_product_detail(catalog, product_id, show_related=True)
View detailed information for a product by ID.
- Returns: `True` if product found, `False` otherwise

#### get_related_products(catalog, product_id, limit=5)
Get related products from the same category.
- Returns: List of related products (excluding the current product)

#### display_product_detail(product, related_products=None)
Display formatted product details to console.

#### list_all_products_summary(catalog)
Display a summary list of all products with their IDs.

#### interactive_product_viewer(catalog)
Launch an interactive CLI for browsing product details.