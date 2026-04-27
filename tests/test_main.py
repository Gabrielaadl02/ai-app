from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome to FastAPI" in response.text
    assert "Home" in response.text
    assert "About" in response.text
    assert "Contact" in response.text

def test_read_about():
    response = client.get("/about")
    assert response.status_code == 200
    assert "About Us" in response.text

def test_read_contact():
    response = client.get("/contact")
    assert response.status_code == 200
    assert "Contact Us" in response.text
