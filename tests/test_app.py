import pytest
from unittest.mock import patch

from app import app
from inventory import inventory


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        inventory.clear()
        inventory.append(
            {
                "id": 1,
        "product_name": "Office chair",
        "brand": "Timberline",
        "ingredients": "Wood, fabric",
        "barcode": "5774081115200",
        "quantity": 8,
        "price": 159.99,
            }
        )
        yield client


def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1
    assert data[0]["product_name"] == "Office chair"


def test_get_single_inventory(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["brand"] == "Timberline"


def test_get_missing_item(client):
    response = client.get("/inventory/99")

    assert response.status_code == 404


def test_create_inventory(client):
    new_item = {
        "product_name": "Bread",
        "brand": "Super Loaf",
        "barcode": "123456",
        "quantity": 20,
        "price": 3.50,
    }

    response = client.post("/inventory", json=new_item)

    assert response.status_code == 201

    data = response.get_json()

    assert data["product_name"] == "Bread"


def test_create_inventory_with_invalid_json(client):
    response = client.post(
        "/inventory",
        data="not-json",
        content_type="application/json",
    )

    assert response.status_code == 400

    data = response.get_json()

    assert data["message"] == "No data provided"


def test_update_inventory(client):
    update_data = {
        "price": 7.99,
        "quantity": 50,
    }

    response = client.patch("/inventory/1", json=update_data)

    assert response.status_code == 200

    data = response.get_json()

    assert data["price"] == 7.99
    assert data["quantity"] == 50


def test_delete_inventory(client):
    response = client.delete("/inventory/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Item deleted"


@patch("OpenFoodFacts.requests.get")
def test_search_openfoodfacts(mock_get, client):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Book",
            "brands": "Brand",
            "ingredients_text": "Paper, ink",
        },
    }

    response = client.get("/search/123456")

    assert response.status_code == 200

    data = response.get_json()

    assert data["product_name"] == "Book"
    assert data["brand"] == "Brand"


@patch("OpenFoodFacts.requests.get")
def test_search_openfoodfacts_failure(mock_get, client):
    mock_get.return_value.status_code = 404

    response = client.get("/search/000000")

    assert response.status_code == 404
