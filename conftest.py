"""
Pytest configuration and shared fixtures for FakeStore API tests.
"""
import pytest
import requests

BASE_URL = "https://fakestoreapi.com"

# Expected product structure keys as per assignment requirements
PRODUCT_KEYS = ["id", "title", "price", "category", "image", "rating"]


@pytest.fixture(scope="module")
def base_url():
    """Base URL for the FakeStore API."""
    return BASE_URL


@pytest.fixture(scope="module")
def api_client(base_url):
    """Reusable requests session for API calls."""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    return session


def get_products(api_client, base_url):
    """Helper: Fetch all products."""
    response = api_client.get(f"{base_url}/products")
    return response


def get_product_by_id(api_client, base_url, product_id):
    """Helper: Fetch a single product by ID."""
    response = api_client.get(f"{base_url}/products/{product_id}")
    return response


def create_product(api_client, base_url, product_data):
    """Helper: Create a new product."""
    response = api_client.post(f"{base_url}/products", json=product_data)
    return response


def get_categories(api_client, base_url):
    """Helper: Fetch all product categories."""
    response = api_client.get(f"{base_url}/products/categories")
    return response


def get_products_by_category(api_client, base_url, category):
    """Helper: Fetch products filtered by category."""
    response = api_client.get(f"{base_url}/products/category/{category}")
    return response


def validate_product_structure(product):
    """
    Validate that a product has the required structure.
    Returns (is_valid, missing_keys).
    """
    if not isinstance(product, dict):
        return False, ["Product is not a dict"]
    missing = [key for key in PRODUCT_KEYS if key not in product]
    return len(missing) == 0, missing


def validate_rating_structure(rating):
    """Validate rating object has rate and count."""
    if not isinstance(rating, dict):
        return False
    return "rate" in rating and "count" in rating
