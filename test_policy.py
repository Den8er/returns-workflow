import pytest
from fastapi.testclient import TestClient
from app import api

client = TestClient(api)


@pytest.mark.parametrize("days,value,condition,rule", [
    (31, 25000, "damaged", "R1"), (31, 100, "sealed", "R2"),
    (30, 20000, "sealed", "R3"), (1, 100, "opened", "R3"), (30, 19999, "sealed", "R4")
])
def test_policy(days, value, condition, rule):
    response = client.post("/decisions", json={"days_since_delivery": days, "value_cents": value, "condition": condition})
    assert response.status_code == 200
    assert response.json()["rule"] == rule


def test_input_validation():
    assert client.post("/decisions", json={"days_since_delivery": -1, "value_cents": 0, "condition": "other"}).status_code == 422
