"""Tests for product API endpoints."""

from fastapi.testclient import TestClient


def create_test_product(
    client: TestClient,
    name: str = "Techwear Jacket",
    category: str = "Jackets",
    description: str | None = "Water-resistant black jacket",
    price: float = 129.99,
    stock: int = 12,
    is_active: bool = True,
) -> dict:
    """
    Create product through API and return response JSON.

    Args:
        client: FastAPI test client.
        name: Product name.
        category: Product category.
        description: Product description.
        price: Product price.
        stock: Product stock amount.
        is_active: Product active status.

    Returns:
        Created product data.
    """
    response = client.post(
        "/products/",
        json={
            "name": name,
            "category": category,
            "description": description,
            "price": price,
            "stock": stock,
            "is_active": is_active,
        },
    )

    assert response.status_code == 201

    return response.json()


def test_root_endpoint(client: TestClient) -> None:
    """Test root endpoint."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "FastAPI Product Catalog API is running",
        "docs": "/docs",
    }


def test_create_product(client: TestClient) -> None:
    """Test product creation endpoint."""
    payload = {
        "name": "Techwear Jacket",
        "category": "Jackets",
        "description": "Water-resistant black jacket with multiple pockets",
        "price": 129.99,
        "stock": 12,
        "is_active": True,
    }

    response = client.post("/products/", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == payload["name"]
    assert data["category"] == payload["category"]
    assert data["description"] == payload["description"]
    assert data["price"] == payload["price"]
    assert data["stock"] == payload["stock"]
    assert data["is_active"] is True
    assert "created_at" in data


def test_get_products(client: TestClient) -> None:
    """Test product list endpoint."""
    create_test_product(
        client=client,
        name="Techwear Jacket",
        category="Jackets",
    )
    create_test_product(
        client=client,
        name="Cargo Pants",
        category="Pants",
        price=89.99,
        stock=7,
    )

    response = client.get("/products/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["name"] == "Techwear Jacket"
    assert data[1]["name"] == "Cargo Pants"


def test_get_product_by_id(client: TestClient) -> None:
    """Test getting one product by id."""
    product = create_test_product(
        client=client,
        name="Urban Hoodie",
        category="Hoodies",
        description="Oversized hoodie",
        price=79.99,
        stock=5,
    )

    response = client.get(f"/products/{product['id']}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product["id"]
    assert data["name"] == "Urban Hoodie"
    assert data["category"] == "Hoodies"


def test_get_product_not_found(client: TestClient) -> None:
    """Test 404 response for missing product."""
    response = client.get("/products/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_update_product(client: TestClient) -> None:
    """Test partial product update endpoint."""
    product = create_test_product(
        client=client,
        name="Old Jacket",
        category="Jackets",
        description="Old description",
        price=100.0,
        stock=3,
    )

    response = client.patch(
        f"/products/{product['id']}",
        json={
            "name": "Updated Jacket",
            "price": 149.99,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product["id"]
    assert data["name"] == "Updated Jacket"
    assert data["price"] == 149.99
    assert data["category"] == "Jackets"
    assert data["description"] == "Old description"


def test_update_product_not_found(client: TestClient) -> None:
    """Test 404 response while updating missing product."""
    response = client.patch(
        "/products/999",
        json={
            "name": "Updated Product",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_delete_product(client: TestClient) -> None:
    """Test product deletion endpoint."""
    product = create_test_product(
        client=client,
        name="Delete Me",
        category="Test",
        description="Temporary product",
        price=10.0,
        stock=1,
    )

    delete_response = client.delete(f"/products/{product['id']}")

    assert delete_response.status_code == 204
    assert delete_response.content == b""

    get_response = client.get(f"/products/{product['id']}")

    assert get_response.status_code == 404


def test_delete_product_not_found(client: TestClient) -> None:
    """Test 404 response while deleting missing product."""
    response = client.delete("/products/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_filter_products_by_category(client: TestClient) -> None:
    """Test product filtering by category."""
    create_test_product(
        client=client,
        name="Jacket One",
        category="Jackets",
        description=None,
        price=120.0,
        stock=10,
    )
    create_test_product(
        client=client,
        name="Pants One",
        category="Pants",
        description=None,
        price=80.0,
        stock=10,
    )

    response = client.get("/products/?category=Jackets")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["category"] == "Jackets"


def test_filter_products_by_active_status(client: TestClient) -> None:
    """Test product filtering by active status."""
    create_test_product(
        client=client,
        name="Active Product",
        category="Test",
        is_active=True,
    )
    create_test_product(
        client=client,
        name="Inactive Product",
        category="Test",
        is_active=False,
    )

    response = client.get("/products/?is_active=false")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Inactive Product"
    assert data[0]["is_active"] is False


def test_search_products_by_name(client: TestClient) -> None:
    """Test product search by name."""
    create_test_product(
        client=client,
        name="Black Techwear Jacket",
        category="Jackets",
        description=None,
        price=120.0,
        stock=10,
    )
    create_test_product(
        client=client,
        name="White Sneakers",
        category="Shoes",
        description=None,
        price=90.0,
        stock=6,
    )

    response = client.get("/products/?search=techwear")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Black Techwear Jacket"


def test_products_pagination(client: TestClient) -> None:
    """Test limit and offset pagination."""
    create_test_product(client=client, name="Product One", category="Test")
    create_test_product(client=client, name="Product Two", category="Test")
    create_test_product(client=client, name="Product Three", category="Test")

    response = client.get("/products/?limit=1&offset=1")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Product Two"


def test_validation_error_on_negative_price(client: TestClient) -> None:
    """Test validation error for invalid product price."""
    response = client.post(
        "/products/",
        json={
            "name": "Invalid Product",
            "category": "Test",
            "description": None,
            "price": -10.0,
            "stock": 1,
            "is_active": True,
        },
    )

    assert response.status_code == 422


def test_validation_error_on_negative_stock(client: TestClient) -> None:
    """Test validation error for invalid stock value."""
    response = client.post(
        "/products/",
        json={
            "name": "Invalid Product",
            "category": "Test",
            "description": None,
            "price": 10.0,
            "stock": -1,
            "is_active": True,
        },
    )

    assert response.status_code == 422


def test_validation_error_on_short_name(client: TestClient) -> None:
    """Test validation error for too short product name."""
    response = client.post(
        "/products/",
        json={
            "name": "A",
            "category": "Test",
            "description": None,
            "price": 10.0,
            "stock": 1,
            "is_active": True,
        },
    )

    assert response.status_code == 422