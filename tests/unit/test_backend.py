import pytest
# CHG: CHG-NEWPROJECT-2026-001
from src.backend.main import app

@pytest.fixture
def test_client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_app_import():
    assert app is not None

def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200