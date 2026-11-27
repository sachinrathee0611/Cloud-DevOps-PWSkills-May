import pytest
from app import app

@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    return app.test_client

def test_home(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "This is the HOMEPAGE of my Flask application, where we are implementing CICD!!"

def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {"status": "OK"}

def test_add(client):
    response = client.post('/add', json={"a": 2, "b": 3})
    assert response.status_code == 200
    assert response.get_json()["result"] == 5

def test_subtract(client):
    response = client.post('/subtract', json={"a": 20, "b": 13})
    assert response.status_code == 200
    assert response.get_json()["result"] == 7

def test_multiply(client):
    response = client.post('/multiply', json={"a": 2, "b": 13})
    assert response.status_code == 200
    assert response.get_json()["result"] == 26

def test_divide(client):
    response = client.post('/divide', json={"a": 15, "b": 5})
    assert response.status_code == 200
    assert response.get_json()["result"] == 3

def test_divide_by_zero(client):
    response = client.post('/divide', json={"a": 15, "b": 0})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Division by 0 is NOT ALLOWED!!!"

def test_invalid_payload(client):
    response = client.post('/add', json={"a": "Ravan", "b": 10})
    assert response.status_code == 400

