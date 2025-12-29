import pytest
from memo.engine import InMemoryDatabase

@pytest.fixture
def db():
    return InMemoryDatabase(
        tables={
            "users": [
                {"id": 1, "email": "a@test.com", "age": 22},
                {"id": 2, "email": "b@test.com", "age": 19},
            ]
        }
    )