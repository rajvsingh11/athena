from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_register_login_and_get_me():
    email = f"auth-{uuid4().hex}@example.com"
    password = "Athena-test-password-123"

    # 1. Register
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Athena Test",
            "email": email,
            "password": password,
        },
    )

    assert register_response.status_code == 201

    user_data = register_response.json()

    assert user_data["email"] == email
    assert "password" not in user_data
    assert "password_hash" not in user_data

    # 2. Log in
    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]
    assert token

    # 3. Access the protected endpoint
    me_response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert me_response.status_code == 200
    assert me_response.json()["email"] == email


def test_login_with_wrong_password():
    email = f"auth-{uuid4().hex}@example.com"
    password = "Athena-test-password-123"

    client.post(
        "/api/v1/auth/register",
        json={
            "name": "Athena Test",
            "email": email,
            "password": password,
        },
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "incorrect-password",
        },
    )

    assert response.status_code == 401


def test_protected_endpoint_without_token():
    response = client.get("/api/v1/auth/me")

    assert response.status_code == 403 or response.status_code == 401