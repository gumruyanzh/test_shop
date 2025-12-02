"""
Unit tests for product categorization functionality.
"""

import unittest
from decimal import Decimal
from product import Product, ProductCategory, ProductCatalog


class TestProductCategory(unittest.TestCase):
    """Test cases for ProductCategory enum."""

    def test_category_values(self):
        """Test that categories have correct values."""
        self.assertEqual(ProductCategory.COFFEE.value, "coffee")
        self.assertEqual(ProductCategory.TEA.value, "tea")

    def test_from_string_coffee(self):
        """Test converting 'coffee' string to category."""
        category = ProductCategory.from_string("coffee")
        self.assertEqual(category, ProductCategory.COFFEE)

    def test_from_string_tea(self):
        """Test converting 'tea' string to category."""
        category = ProductCategory.from_string("tea")
        self.assertEqual(category, ProductCategory.TEA)

    def test_from_string_case_insensitive(self):
        """Test that from_string is case-insensitive."""
        self.assertEqual(ProductCategory.from_string("COFFEE"), ProductCategory.COFFEE)
        self.assertEqual(ProductCategory.from_string("Coffee"), ProductCategory.COFFEE)
        self.assertEqual(ProductCategory.from_string("TEA"), ProductCategory.TEA)
        self.assertEqual(ProductCategory.from_string("Tea"), ProductCategory.TEA)

    def test_from_string_invalid(self):
        """Test that invalid category string raises ValueError."""
        with self.assertRaises(ValueError) as context:
            ProductCategory.from_string("juice")
        self.assertIn("Invalid category", str(context.exception))


class TestProduct(unittest.TestCase):
    """Test cases for Product class."""

    def test_create_coffee_product(self):
        """Test creating a coffee product."""
        product = Product(
            id=1,
            name="Espresso",
            category=ProductCategory.COFFEE,
            price=Decimal("12.99")
        )
        self.assertEqual(product.id, 1)
        self.assertEqual(product.name, "Espresso")
        self.assertEqual(product.category, ProductCategory.COFFEE)
        self.assertEqual(product.price, Decimal("12.99"))

    def test_create_tea_product(self):
        """Test creating a tea product."""
        product = Product(
            id=2,
            name="Green Tea",
            category=ProductCategory.TEA,
            price=Decimal("8.99"),
            description="Organic green tea"
        )
        self.assertEqual(product.id, 2)
        self.assertEqual(product.name, "Green Tea")
        self.assertEqual(product.category, ProductCategory.TEA)
        self.assertEqual(product.description, "Organic green tea")

    def test_is_coffee(self):
        """Test is_coffee method."""
        coffee = Product(1, "Coffee", ProductCategory.COFFEE, Decimal("10.00"))
        tea = Product(2, "Tea", ProductCategory.TEA, Decimal("8.00"))

        self.assertTrue(coffee.is_coffee())
        self.assertFalse(tea.is_coffee())

    def test_is_tea(self):
        """Test is_tea method."""
        coffee = Product(1, "Coffee", ProductCategory.COFFEE, Decimal("10.00"))
        tea = Product(2, "Tea", ProductCategory.TEA, Decimal("8.00"))

        self.assertTrue(tea.is_tea())
        self.assertFalse(coffee.is_tea())

    def test_get_category_display(self):
        """Test get_category_display method."""
        coffee = Product(1, "Coffee", ProductCategory.COFFEE, Decimal("10.00"))
        tea = Product(2, "Tea", ProductCategory.TEA, Decimal("8.00"))

        self.assertEqual(coffee.get_category_display(), "Coffee")
        self.assertEqual(tea.get_category_display(), "Tea")

    def test_empty_name_raises_error(self):
        """Test that empty product name raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Product(1, "", ProductCategory.COFFEE, Decimal("10.00"))
        self.assertIn("name cannot be empty", str(context.exception))

    def test_negative_price_raises_error(self):
        """Test that negative price raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Product(1, "Coffee", ProductCategory.COFFEE, Decimal("-5.00"))
        self.assertIn("price cannot be negative", str(context.exception))


class TestProductCatalog(unittest.TestCase):
    """Test cases for ProductCatalog class."""

    def setUp(self):
        """Set up test catalog."""
        self.catalog = ProductCatalog()

    def test_add_coffee_product(self):
        """Test adding a coffee product to catalog."""
        product = self.catalog.add_product(
            name="Espresso",
            category=ProductCategory.COFFEE,
            price=Decimal("12.99")
        )
        self.assertEqual(product.id, 1)
        self.assertEqual(product.name, "Espresso")
        self.assertEqual(product.category, ProductCategory.COFFEE)
        self.assertEqual(len(self.catalog.get_all_products()), 1)

    def test_add_tea_product(self):
        """Test adding a tea product to catalog."""
        product = self.catalog.add_product(
            name="Green Tea",
            category=ProductCategory.TEA,
            price=Decimal("8.99")
        )
        self.assertEqual(product.id, 1)
        self.assertEqual(product.name, "Green Tea")
        self.assertEqual(product.category, ProductCategory.TEA)

    def test_get_products_by_category_coffee(self):
        """Test getting products by coffee category."""
        self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        self.catalog.add_product("Latte", ProductCategory.COFFEE, Decimal("14.99"))
        self.catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))

        coffee_products = self.catalog.get_products_by_category(ProductCategory.COFFEE)
        self.assertEqual(len(coffee_products), 2)
        self.assertTrue(all(p.category == ProductCategory.COFFEE for p in coffee_products))

    def test_get_products_by_category_tea(self):
        """Test getting products by tea category."""
        self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        self.catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))
        self.catalog.add_product("Black Tea", ProductCategory.TEA, Decimal("7.99"))

        tea_products = self.catalog.get_products_by_category(ProductCategory.TEA)
        self.assertEqual(len(tea_products), 2)
        self.assertTrue(all(p.category == ProductCategory.TEA for p in tea_products))

    def test_get_coffee_products(self):
        """Test get_coffee_products convenience method."""
        self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        self.catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))
        self.catalog.add_product("Cappuccino", ProductCategory.COFFEE, Decimal("13.99"))

        coffee_products = self.catalog.get_coffee_products()
        self.assertEqual(len(coffee_products), 2)
        self.assertEqual(coffee_products[0].name, "Espresso")
        self.assertEqual(coffee_products[1].name, "Cappuccino")

    def test_get_tea_products(self):
        """Test get_tea_products convenience method."""
        self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        self.catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))
        self.catalog.add_product("Earl Grey", ProductCategory.TEA, Decimal("9.99"))

        tea_products = self.catalog.get_tea_products()
        self.assertEqual(len(tea_products), 2)
        self.assertEqual(tea_products[0].name, "Green Tea")
        self.assertEqual(tea_products[1].name, "Earl Grey")

    def test_get_product_by_id(self):
        """Test getting a product by ID."""
        product1 = self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        product2 = self.catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))

        found_product = self.catalog.get_product_by_id(product2.id)
        self.assertIsNotNone(found_product)
        self.assertEqual(found_product.name, "Green Tea")

    def test_get_product_by_id_not_found(self):
        """Test getting a non-existent product by ID."""
        self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        found_product = self.catalog.get_product_by_id(999)
        self.assertIsNone(found_product)

    def test_get_all_products(self):
        """Test getting all products."""
        self.catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        self.catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))
        self.catalog.add_product("Latte", ProductCategory.COFFEE, Decimal("14.99"))

        all_products = self.catalog.get_all_products()
        self.assertEqual(len(all_products), 3)

    def test_get_categories(self):
        """Test getting all available categories."""
        categories = self.catalog.get_categories()
        self.assertEqual(len(categories), 2)
        self.assertIn(ProductCategory.COFFEE, categories)
        self.assertIn(ProductCategory.TEA, categories)

    def test_incremental_ids(self):
        """Test that product IDs are assigned incrementally."""
        product1 = self.catalog.add_product("Product 1", ProductCategory.COFFEE, Decimal("10.00"))
        product2 = self.catalog.add_product("Product 2", ProductCategory.TEA, Decimal("10.00"))
        product3 = self.catalog.add_product("Product 3", ProductCategory.COFFEE, Decimal("10.00"))

        self.assertEqual(product1.id, 1)
        self.assertEqual(product2.id, 2)
        self.assertEqual(product3.id, 3)

    def test_empty_catalog(self):
        """Test behavior with empty catalog."""
        self.assertEqual(len(self.catalog.get_all_products()), 0)
        self.assertEqual(len(self.catalog.get_coffee_products()), 0)
        self.assertEqual(len(self.catalog.get_tea_products()), 0)


if __name__ == '__main__':
    unittest.main()
