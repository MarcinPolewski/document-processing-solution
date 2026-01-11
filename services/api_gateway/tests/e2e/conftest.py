import pytest
import uuid


@pytest.fixture()
def base_url() -> str:
    return "http://localhost:8080"


@pytest.fixture()
def unique_user():
    uid = uuid.uuid4().hex[:8]
    return {
        "username": f"user_{uid}",
        "email": f"user_{uid}@example.com",
        "password": "SecurePassword123!"
    }


@pytest.fixture
def another_unique_user():
    uid = uuid.uuid4().hex[:8]
    return {
        "username": f"other_user_{uid}",
        "email": f"other_user_{uid}@example.com",
        "password": "SecurePassword123!",
    }
