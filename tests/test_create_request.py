import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_request():
    response = client.post("/create_request", data={
        "clientName": "Test",
        "phone": "123",
        "address": "Addr",
        "problemText": "Leak"
    })
    assert response.status_code == 303