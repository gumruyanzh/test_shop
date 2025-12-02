"""
Sample product data for the test shop.
"""

from decimal import Decimal
from product import ProductCatalog, ProductCategory


def load_sample_products(catalog: ProductCatalog) -> None:
    """Load sample coffee and tea products into the catalog."""

    # Coffee products
    catalog.add_product(
        name="Ethiopian Yirgacheffe",
        category=ProductCategory.COFFEE,
        price=Decimal("15.99"),
        description="Light roast with floral and citrus notes"
    )

    catalog.add_product(
        name="Colombian Supremo",
        category=ProductCategory.COFFEE,
        price=Decimal("13.99"),
        description="Medium roast with chocolate and nutty flavors"
    )

    catalog.add_product(
        name="Italian Espresso Blend",
        category=ProductCategory.COFFEE,
        price=Decimal("16.99"),
        description="Dark roast perfect for espresso"
    )

    catalog.add_product(
        name="Costa Rican Tarrazu",
        category=ProductCategory.COFFEE,
        price=Decimal("14.99"),
        description="Medium roast with bright acidity"
    )

    # Tea products
    catalog.add_product(
        name="English Breakfast Tea",
        category=ProductCategory.TEA,
        price=Decimal("8.99"),
        description="Classic black tea blend"
    )

    catalog.add_product(
        name="Jasmine Green Tea",
        category=ProductCategory.TEA,
        price=Decimal("10.99"),
        description="Green tea with jasmine flowers"
    )

    catalog.add_product(
        name="Earl Grey",
        category=ProductCategory.TEA,
        price=Decimal("9.99"),
        description="Black tea with bergamot oil"
    )

    catalog.add_product(
        name="Chamomile Herbal Tea",
        category=ProductCategory.TEA,
        price=Decimal("7.99"),
        description="Caffeine-free herbal tea for relaxation"
    )

    catalog.add_product(
        name="Matcha Powder",
        category=ProductCategory.TEA,
        price=Decimal("19.99"),
        description="Premium ceremonial grade matcha"
    )


if __name__ == "__main__":
    # Create catalog and load sample data
    catalog = ProductCatalog()
    load_sample_products(catalog)

    # Display products by category
    print("=" * 60)
    print("COFFEE PRODUCTS")
    print("=" * 60)
    for product in catalog.get_coffee_products():
        print(f"\n{product.name}")
        print(f"  ID: {product.id}")
        print(f"  Price: ${product.price}")
        print(f"  Category: {product.get_category_display()}")
        print(f"  Description: {product.description}")

    print("\n" + "=" * 60)
    print("TEA PRODUCTS")
    print("=" * 60)
    for product in catalog.get_tea_products():
        print(f"\n{product.name}")
        print(f"  ID: {product.id}")
        print(f"  Price: ${product.price}")
        print(f"  Category: {product.get_category_display()}")
        print(f"  Description: {product.description}")

    print("\n" + "=" * 60)
    print(f"\nTotal Coffee Products: {len(catalog.get_coffee_products())}")
    print(f"Total Tea Products: {len(catalog.get_tea_products())}")
    print(f"Total Products: {len(catalog.get_all_products())}")
