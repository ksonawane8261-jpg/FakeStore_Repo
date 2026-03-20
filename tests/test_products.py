from utilities.logger import get_logger

logger = get_logger()

def test_get_all_products(api):
    response = api.get("/products")
    assert response.status_code == 200
    assert isinstance(response.json(),list)

def test_add_product(api):
    from data.payloads import new_product
    response = api.post("/products",new_product())
    assert response.status_code == 200 or response.status_code == 201
    assert response.json()["title"] == "Test Product"

def test_update_product(api):
    payload = {"title" : "Updated Product"}

    response = api.put("/products/1",payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Product"

def test_products(api):
    response = api.get("/products")

    logger.info(f"Status Code: {response.status_code}")
    logger.info(f"Response: {response.text}")

    assert response.status_code == 200


def test_delete_product(api):
    response = api.delete("/products/1")
    assert response.status_code == 200