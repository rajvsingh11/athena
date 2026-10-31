from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def create_authenticated_user():
    email = f"profile-{uuid4().hex}@example.com"
    password = "Athena-test-password-123"

    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Profile Test User",
            "email": email,
            "password": password,
        },
    )

    assert register_response.status_code == 201

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def test_profile_lifecycle():
    headers = create_authenticated_user()

    # Create
    create_response = client.post(
        "/api/v1/profiles/me",
        headers=headers,
        json={
            "gender": "female",
            "activity_level": "moderate",
            "dietary_preference": "vegetarian",
            "fitness_goal": "weight_gain",
        },
    )

    assert create_response.status_code == 201

    # Retrieve
    get_response = client.get(
        "/api/v1/profiles/me",
        headers=headers,
    )

    assert get_response.status_code == 200
    assert get_response.json()["activity_level"] == "moderate"

    # Partial update
    update_response = client.patch(
        "/api/v1/profiles/me",
        headers=headers,
        json={
            "dietary_preference": "vegan"
        },
    )

    assert update_response.status_code == 200

    updated = update_response.json()

    assert updated["dietary_preference"] == "vegan"
    assert updated["activity_level"] == "moderate"


def test_profile_requires_authentication():
    response = client.get("/api/v1/profiles/me")

    assert response.status_code == 401