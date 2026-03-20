"""
API tests for FakeStore API - Products endpoints.
https://fakestoreapi.com
"""
import pytest
from conftest import (
    get_products,
    get_product_by_id,
    create_product,
    get_categories,
    get_products_by_category,
    validate_product_structure,
    validate_rating_structure,
)


class TestGetAllProducts:
    """Tests for GET /products endpoint."""

    def test_get_products_returns_list_with_valid_structure(
        self, api_client, base_url
    ):
        """Verify GET /products returns a list of products with valid structure."""
        response = get_products(api_client, base_url)

        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}: {response.text}"
        )

        products = response.json()
        assert isinstance(products, list), "Response should be a list"
        assert len(products) > 0, "Products list should not be empty"

        for product in products:
            is_valid, missing = validate_product_structure(product)
            assert is_valid, f"Product missing required keys: {missing}"

            # Validate rating structure (nested object)
            rating = product.get("rating")
            assert validate_rating_structure(rating), (
                f"Rating should have 'rate' and 'count': {rating}"
            )

            # Validate data types
            assert isinstance(product["id"], int)
            assert isinstance(product["title"], str)
            assert isinstance(product["price"], (int, float))
            assert isinstance(product["category"], str)
            assert isinstance(product["image"], str)


class TestGetProductById:
    """Tests for GET /products/{id} endpoint."""

    def test_get_product_by_valid_id_returns_correct_data(
        self, api_client, base_url
    ):
        """Verify fetching a single product by ID returns correct data."""
        product_id = 1
        response = get_product_by_id(api_client, base_url, product_id)

        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}: {response.text}"
        )

        product = response.json()
        is_valid, missing = validate_product_structure(product)
        assert is_valid, f"Product missing required keys: {missing}"

        assert product["id"] == product_id, (
            f"Expected id {product_id}, got {product['id']}"
        )
        assert product["title"], "Title should not be empty"
        assert product["price"] >= 0, "Price should be non-negative"

    def test_get_product_by_invalid_id_returns_error(
        self, api_client, base_url
    ):
        """Negative test: Verify invalid product ID returns appropriate error."""
        invalid_id = 99999  # Non-existent product ID
        response = get_product_by_id(api_client, base_url, invalid_id)

        # FakeStore API may return 200 with empty object, 404, or non-JSON response
        # The key assertion: invalid ID should NOT return valid product data
        if response.status_code == 200 and response.text.strip():
            try:
                data = response.json()
                # Empty object or missing id indicates not found
                assert not data or "id" not in data or data.get("id") != invalid_id, (
                    "Invalid ID should not return valid product data"
                )
            except ValueError:
                # Non-JSON response (e.g. empty or HTML) - acceptable for error case
                pass
        else:
            # 404, 400, or empty response - all valid error responses
            assert response.status_code in (404, 400, 500) or not response.text.strip(), (
                f"Invalid ID should return error status or empty response, "
                f"got {response.status_code}"
            )


class TestPostProduct:
    """Tests for POST /products endpoint."""

    def test_create_product_returns_created_object_with_id(
        self, api_client, base_url
    ):
        """Verify creating a new product returns the created object with an ID."""
        new_product = {
            "title": "Test Product",
            "price": 13.5,
            "description": "Test description for API automation",
            "category": "electronics",
            "image": "https://example.com/image.png",
        }

        response = create_product(api_client, base_url, new_product)

        assert response.status_code in (200, 201), (
            f"Expected 200/201, got {response.status_code}: {response.text}"
        )

        created = response.json()
        assert "id" in created, "Created product must have an ID"
        assert isinstance(created["id"], (int, float)), (
            "ID should be numeric"
        )

        # Verify submitted data is reflected
        assert created.get("title") == new_product["title"]
        assert created.get("price") == new_product["price"]
        assert created.get("category") == new_product["category"]


class TestGetCategories:
    """Tests for GET /products/categories endpoint."""

    def test_get_categories_returns_all_categories(
        self, api_client, base_url
    ):
        """Verify all product categories are returned."""
        response = get_categories(api_client, base_url)

        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}: {response.text}"
        )

        categories = response.json()
        assert isinstance(categories, list), "Categories should be a list"
        assert len(categories) > 0, "Categories list should not be empty"

        expected_categories = [
            "electronics",
            "jewelery",
            "men's clothing",
            "women's clothing",
        ]
        for cat in expected_categories:
            assert cat in categories, f"Expected category '{cat}' not found"


class TestGetProductsByCategory:
    """Tests for GET /products/category/{category} endpoint."""

    def test_filter_products_by_category_works_correctly(
        self, api_client, base_url
    ):
        """Verify filtering products by category works correctly."""
        category = "electronics"
        response = get_products_by_category(api_client, base_url, category)

        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}: {response.text}"
        )

        products = response.json()
        assert isinstance(products, list), "Response should be a list"

        for product in products:
            assert product.get("category") == category, (
                f"Product category should be '{category}', got "
                f"'{product.get('category')}'"
            )
            is_valid, missing = validate_product_structure(product)
            assert is_valid, f"Product missing required keys: {missing}"
