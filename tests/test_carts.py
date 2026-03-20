def test_get_carts(api):
    response = api.get("/carts")
    assert response.status_code == 200
    