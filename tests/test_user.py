def test_users(api):
    response = api.get("/users")
    assert response.status_code == 200

