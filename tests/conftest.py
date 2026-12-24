from app import app, init_db, seed_users
import pytest

@pytest.fixture
def client():
    app.config["TESTING"] = True
    init_db()
    seed_users()
    with app.app_context():
        yield app.test_client()

@pytest.fixture
def authenticated_client(client):
    response = client.post(
        "/login",
        data={
            "username":"lab_user",
            "password":"CyberLab123!"
        }
    )
    assert response.status_code == 302

    return client