"""
Product detail view module for the test shop.
Provides functionality to view detailed product information.
"""

from typing import List, Optional
from product import Product, ProductCatalog


def display_product_detail(product: Product, related_products: Optional[List[Product]] = None) -> None:
    """
    Display detailed information for a single product.

    Args:
        product: The product to display
        related_products: Optional list of related products to show
    """
    print("\n" + "=" * 70)
    print("PRODUCT DETAILS")
    print("=" * 70)
    print(f"\nProduct ID:   {product.id}")
    print(f"Name:         {product.name}")
    print(f"Category:     {product.get_category_display()}")
    print(f"Price:        ${product.price}")
    print(f"\nDescription:")
    print(f"  {product.description if product.description else 'No description available'}")

    if related_products:
        print("\n" + "-" * 70)
        print("RELATED PRODUCTS (Same Category)")
        print("-" * 70)
        for related in related_products:
            print(f"\n  [{related.id}] {related.name} - ${related.price}")
            if related.description:
                # Truncate long descriptions for related products
                desc = related.description[:60] + "..." if len(related.description) > 60 else related.description
                print(f"      {desc}")

    print("\n" + "=" * 70)


def get_related_products(catalog: ProductCatalog, product_id: int, limit: int = 5) -> List[Product]:
    """
    Get related products from the same category.

    Args:
        catalog: The product catalog
        product_id: The ID of the current product
        limit: Maximum number of related products to return (default: 5)

    Returns:
        List of related products, excluding the current product
    """
    product = catalog.get_product_by_id(product_id)
    if not product:
        return []

    related = [p for p in catalog.get_products_by_category(product.category)
               if p.id != product_id]
    return related[:limit]


def view_product_detail(catalog: ProductCatalog, product_id: int, show_related: bool = True) -> bool:
    """
    View detailed information for a product by ID.

    Args:
        catalog: The product catalog
        product_id: The ID of the product to view
        show_related: Whether to show related products (default: True)

    Returns:
        True if the product was found and displayed, False otherwise
    """
    product = catalog.get_product_by_id(product_id)

    if product is None:
        print(f"\n{'=' * 70}")
        print(f"ERROR: Product with ID {product_id} not found")
        print(f"{'=' * 70}\n")
        return False

    related_products = get_related_products(catalog, product_id) if show_related else None
    display_product_detail(product, related_products)
    return True


def list_all_products_summary(catalog: ProductCatalog) -> None:
    """
    Display a summary list of all products with their IDs.

    Args:
        catalog: The product catalog
    """
    products = catalog.get_all_products()

    if not products:
        print("\nNo products available in the catalog.")
        return

    print("\n" + "=" * 70)
    print("ALL PRODUCTS")
    print("=" * 70)

    for product in products:
        print(f"[{product.id}] {product.name}")
        print(f"    Category: {product.get_category_display()} | Price: ${product.price}")

    print("=" * 70)
    print(f"Total Products: {len(products)}")
    print("=" * 70 + "\n")


def interactive_product_viewer(catalog: ProductCatalog) -> None:
    """
    Interactive CLI for viewing product details.

    Args:
        catalog: The product catalog with products loaded
    """
    print("\n" + "=" * 70)
    print("WELCOME TO THE PRODUCT DETAIL VIEWER")
    print("=" * 70)

    while True:
        print("\nOptions:")
        print("  [L] List all products")
        print("  [V] View product details by ID")
        print("  [Q] Quit")

        choice = input("\nEnter your choice: ").strip().upper()

        if choice == 'Q':
            print("\nThank you for using the Product Detail Viewer!")
            break
        elif choice == 'L':
            list_all_products_summary(catalog)
        elif choice == 'V':
            try:
                product_id = int(input("Enter product ID: ").strip())
                view_product_detail(catalog, product_id)
            except ValueError:
                print("\nError: Please enter a valid numeric product ID.")
            except KeyboardInterrupt:
                print("\n\nOperation cancelled.")
                break
        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    from sample_data import load_sample_products

    # Create catalog and load sample data
    catalog = ProductCatalog()
    load_sample_products(catalog)

    # Start interactive viewer
    interactive_product_viewer(catalog)
