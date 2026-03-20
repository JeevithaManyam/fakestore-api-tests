# FakeStore API Test Automation

Automated API tests for [FakeStore API](https://fakestoreapi.com) using Python, pytest, and requests.

## API Under Test

- **Base URL:** https://fakestoreapi.com
- **Documentation:** https://fakestoreapi.com/docs

## Test Scenarios Covered

| # | Endpoint | Description |
|---|----------|-------------|
| 1 | `GET /products` | Verify returns list of products with valid structure (id, title, price, category, image, rating) |
| 2 | `GET /products/{id}` | Verify fetching single product by ID returns correct data |
| 3 | `POST /products` | Verify creating new product returns created object with ID |
| 4 | `GET /products/categories` | Verify all product categories are returned |
| 5 | `GET /products/category/{category}` | Verify filtering products by category works correctly |
| 6 | `GET /products/{id}` (negative) | Verify invalid product ID returns appropriate error |

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd fakestore-api-tests
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - Windows (PowerShell): `.\venv\Scripts\Activate.ps1`
   - Windows (CMD): `venv\Scripts\activate.bat`
   - Linux/macOS: `source venv/bin/activate`

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run all tests:
```bash
pytest
```

Run with verbose output:
```bash
pytest -v
```

Run and generate HTML report:
```bash
pytest --html=report.html --self-contained-html
```

Run a specific test class:
```bash
pytest tests/test_products_api.py::TestGetAllProducts -v
```

Run a specific test:
```bash
pytest tests/test_products_api.py::TestGetAllProducts::test_get_products_returns_list_with_valid_structure -v
```

## Project Structure

```
fakestore-api-tests/
├── conftest.py          # Pytest fixtures and helper functions
├── requirements.txt     # Python dependencies
├── pytest.ini           # Pytest configuration
├── README.md            # This file
└── tests/
    └── test_products_api.py   # API test cases
```

## Technical Details

- **Framework:** pytest
- **HTTP Client:** requests
- **Fixtures:** Reusable `api_client` and `base_url` fixtures
- **Helpers:** Centralized functions for API calls and validation
- **Error Handling:** Assertions with descriptive messages; negative test for invalid product ID

## License

MIT
