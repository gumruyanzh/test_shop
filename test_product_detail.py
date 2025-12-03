"""
Unit tests for product detail view functionality.
"""

import unittest
from decimal import Decimal
from io import StringIO
import sys
from product import ProductCatalog, ProductCategory
from product_detail import (
    get_related_products,
    view_product_detail,
    display_product_detail,
    list_all_products_summary
)


class TestGetRelatedProducts(unittest.TestCase):
    """Test cases for get_related_products function."""

    def setUp(self):
        """Set up test catalog with sample products."""
        self.catalog = ProductCatalog()
        # Add coffee products
        self.coffee1 = self.catalog.add_product(
            "Espresso", ProductCategory.COFFEE, Decimal("12.99"),
            "Strong Italian coffee"
        )
        self.coffee2 = self.catalog.add_product(
            "Latte", ProductCategory.COFFEE, Decimal("14.99"),
            "Smooth coffee with milk"
        )
        self.coffee3 = self.catalog.add_product(
            "Cappuccino", ProductCategory.COFFEE, Decimal("13.99"),
            "Italian coffee with foam"
        )
        # Add tea products
        self.tea1 = self.catalog.add_product(
            "Green Tea", ProductCategory.TEA, Decimal("8.99"),
            "Healthy green tea"
        )
        self.tea2 = self.catalog.add_product(
            "Black Tea", ProductCategory.TEA, Decimal("7.99"),
            "Classic black tea"
        )

    def test_get_related_products_coffee(self):
        """Test getting related coffee products."""
        related = get_related_products(self.catalog, self.coffee1.id)
        self.assertEqual(len(related), 2)
        self.assertIn(self.coffee2, related)
        self.assertIn(self.coffee3, related)
        self.assertNotIn(self.coffee1, related)

    def test_get_related_products_tea(self):
        """Test getting related tea products."""
        related = get_related_products(self.catalog, self.tea1.id)
        self.assertEqual(len(related), 1)
        self.assertIn(self.tea2, related)
        self.assertNotIn(self.tea1, related)

    def test_get_related_products_with_limit(self):
        """Test getting related products with limit."""
        related = get_related_products(self.catalog, self.coffee1.id, limit=1)
        self.assertEqual(len(related), 1)

    def test_get_related_products_invalid_id(self):
        """Test getting related products for invalid product ID."""
        related = get_related_products(self.catalog, 999)
        self.assertEqual(len(related), 0)

    def test_get_related_products_only_one_in_category(self):
        """Test getting related products when only one product in category."""
        catalog = ProductCatalog()
        product = catalog.add_product(
            "Unique Coffee", ProductCategory.COFFEE, Decimal("15.99")
        )
        related = get_related_products(catalog, product.id)
        self.assertEqual(len(related), 0)


class TestViewProductDetail(unittest.TestCase):
    """Test cases for view_product_detail function."""

    def setUp(self):
        """Set up test catalog with sample products."""
        self.catalog = ProductCatalog()
        self.product1 = self.catalog.add_product(
            "Espresso", ProductCategory.COFFEE, Decimal("12.99"),
            "Strong Italian coffee"
        )
        self.product2 = self.catalog.add_product(
            "Latte", ProductCategory.COFFEE, Decimal("14.99"),
            "Smooth coffee with milk"
        )
        self.product3 = self.catalog.add_product(
            "Green Tea", ProductCategory.TEA, Decimal("8.99"),
            "Healthy green tea"
        )

    def test_view_product_detail_found(self):
        """Test viewing details of an existing product."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        result = view_product_detail(self.catalog, self.product1.id)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertTrue(result)
        self.assertIn("PRODUCT DETAILS", output)
        self.assertIn("Espresso", output)
        self.assertIn("$12.99", output)
        self.assertIn("Coffee", output)
        self.assertIn("Strong Italian coffee", output)

    def test_view_product_detail_not_found(self):
        """Test viewing details of a non-existent product."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        result = view_product_detail(self.catalog, 999)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertFalse(result)
        self.assertIn("ERROR", output)
        self.assertIn("not found", output)

    def test_view_product_detail_with_related(self):
        """Test viewing product details with related products."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        result = view_product_detail(self.catalog, self.product1.id, show_related=True)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertTrue(result)
        self.assertIn("RELATED PRODUCTS", output)
        self.assertIn("Latte", output)

    def test_view_product_detail_without_related(self):
        """Test viewing product details without related products."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        result = view_product_detail(self.catalog, self.product1.id, show_related=False)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertTrue(result)
        self.assertNotIn("RELATED PRODUCTS", output)


class TestDisplayProductDetail(unittest.TestCase):
    """Test cases for display_product_detail function."""

    def setUp(self):
        """Set up test catalog with sample products."""
        self.catalog = ProductCatalog()
        self.product = self.catalog.add_product(
            "Espresso", ProductCategory.COFFEE, Decimal("12.99"),
            "Strong Italian coffee"
        )
        self.related = [
            self.catalog.add_product(
                "Latte", ProductCategory.COFFEE, Decimal("14.99"),
                "Smooth coffee with milk"
            ),
            self.catalog.add_product(
                "Cappuccino", ProductCategory.COFFEE, Decimal("13.99"),
                "Italian coffee with foam"
            )
        ]

    def test_display_product_detail_basic(self):
        """Test displaying basic product details."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        display_product_detail(self.product)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertIn("PRODUCT DETAILS", output)
        self.assertIn(str(self.product.id), output)
        self.assertIn(self.product.name, output)
        self.assertIn("Coffee", output)
        self.assertIn("$12.99", output)
        self.assertIn("Strong Italian coffee", output)

    def test_display_product_detail_with_related(self):
        """Test displaying product details with related products."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        display_product_detail(self.product, self.related)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertIn("RELATED PRODUCTS", output)
        self.assertIn("Latte", output)
        self.assertIn("Cappuccino", output)

    def test_display_product_detail_no_description(self):
        """Test displaying product without description."""
        product_no_desc = self.catalog.add_product(
            "Plain Coffee", ProductCategory.COFFEE, Decimal("10.00")
        )

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        display_product_detail(product_no_desc)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertIn("No description available", output)


class TestListAllProductsSummary(unittest.TestCase):
    """Test cases for list_all_products_summary function."""

    def test_list_all_products_summary(self):
        """Test listing all products in summary format."""
        catalog = ProductCatalog()
        catalog.add_product("Espresso", ProductCategory.COFFEE, Decimal("12.99"))
        catalog.add_product("Green Tea", ProductCategory.TEA, Decimal("8.99"))

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        list_all_products_summary(catalog)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertIn("ALL PRODUCTS", output)
        self.assertIn("Espresso", output)
        self.assertIn("Green Tea", output)
        self.assertIn("Total Products: 2", output)

    def test_list_all_products_summary_empty(self):
        """Test listing products when catalog is empty."""
        catalog = ProductCatalog()

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        list_all_products_summary(catalog)

        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()

        self.assertIn("No products available", output)


class TestProductDetailIntegration(unittest.TestCase):
    """Integration tests for product detail functionality."""

    def setUp(self):
        """Set up test catalog with diverse products."""
        self.catalog = ProductCatalog()
        # Add multiple coffee products
        for i in range(1, 6):
            self.catalog.add_product(
                f"Coffee {i}",
                ProductCategory.COFFEE,
                Decimal(f"{10 + i}.99"),
                f"Description for coffee {i}"
            )
        # Add multiple tea products
        for i in range(1, 4):
            self.catalog.add_product(
                f"Tea {i}",
                ProductCategory.TEA,
                Decimal(f"{7 + i}.99"),
                f"Description for tea {i}"
            )

    def test_view_all_products_individually(self):
        """Test viewing all products individually."""
        all_products = self.catalog.get_all_products()
        for product in all_products:
            result = view_product_detail(
                self.catalog, product.id, show_related=False
            )
            self.assertTrue(result)

    def test_related_products_limit_respected(self):
        """Test that related products limit is respected."""
        # Get first coffee product (should have 4 related coffee products)
        coffee_id = self.catalog.get_coffee_products()[0].id
        related = get_related_products(self.catalog, coffee_id, limit=3)
        self.assertEqual(len(related), 3)

    def test_different_categories_not_related(self):
        """Test that products from different categories are not related."""
        coffee_id = self.catalog.get_coffee_products()[0].id
        related = get_related_products(self.catalog, coffee_id)
        # Verify no tea products in related
        for product in related:
            self.assertTrue(product.is_coffee())
            self.assertFalse(product.is_tea())


if __name__ == '__main__':
    unittest.main()
