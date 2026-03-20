import pytest
from utilities.api_client import APIClient

@pytest.fixture(scope="session")
def api():
    return APIClient()