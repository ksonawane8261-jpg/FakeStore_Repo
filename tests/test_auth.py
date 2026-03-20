
from data.payloads import login_payload
import allure
import json

@allure.feature("Auth API")
@allure.story("User Login")
def test_login(api):
    payload = login_payload()

    with allure.step("Send Login Request"):
        response = api.post("/auth/login",payload)

    # Attach request
    allure.attach(
        json.dumps(payload,indent=2),
        name = "Request Payload",
        attachment_type=allure.attachment_type.JSON
    )

    # attach Response
    allure.attach(
        response.text,
        name="Response Body",
        attachment_type = allure.attachment_type.JSON
    )

    # Attach status code
    allure.attach(
        str(response.status_code),
        name="status code",
        attachment_type=allure.attachment_type.TEXT
    )

    allure.attach.file(
        "logs/test.log",
        name="Execution Logs",
        attachment_type=allure.attachment_type.TEXT
    )

    assert response.status_code in [200,201]
    # assert "token" in response.json()