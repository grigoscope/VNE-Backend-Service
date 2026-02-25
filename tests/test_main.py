import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_get_products():
    response = client.get("/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.parametrize(
    "name, category",
    (
        ("newsocks", "socks"),
        ("shirt", "clothing"),
        (None, None),
        ("hat", None),
    )
)
def test_get_products_by_name_or_category(name, category):
    response = client.get(f"/products?name={name}&category={category}")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
def test_create_and_delete_product():
    # start with a fresh list
    resp1 = client.get("/products")
    before = resp1.json()

    # create a new item
    new_item = {"name": "testitem", "price": 12.5, "category": "test"}
    resp2 = client.post("/products", json=new_item)
    assert resp2.status_code == 200
    assert "successfully added" in resp2.text

    # the item should appear in the list
    resp3 = client.get("/products")
    after = resp3.json()
    assert len(after) == len(before) + 1

    # find the new item's id and delete it
    added = next((p for p in after if p["name"] == "testitem"), None)
    assert added is not None
    resp4 = client.delete(f"/products/{added['id']}")
    assert resp4.status_code == 200
    assert "successfully removed" in resp4.text

    # back to original state
    resp5 = client.get("/products")
    assert len(resp5.json()) == len(before)
