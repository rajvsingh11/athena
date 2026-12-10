
from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def create_authenticated_user():

    email = f"health-{uuid4().hex}@example.com"
    password = "Athena-test-password-123"

    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Health Test User",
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


def test_health_profile_requires_consent():

    headers = create_authenticated_user()

    response = client.put(
        "/api/v1/health-profile/me",
        headers=headers,
        json={
            "consent_to_store": False,
            "diagnosis_status": "unsure",
        },
    )

    assert response.status_code == 422


def test_health_profile_lifecycle():

    headers = create_authenticated_user()

    # 1. Create health profile
    create_response = client.put(
        "/api/v1/health-profile/me",
        headers=headers,
        json={
            "consent_to_store": True,
            "diagnosis_status": "self_reported",
            "diagnosis_source": "Gynecologist",
            "symptoms": [
                "irregular_periods",
                "acne",
                "fatigue",
            ],
            "menstrual_pattern": "irregular",
            "last_menstrual_period": "2026-11-15",
        },
    )

    assert create_response.status_code == 200

    created = create_response.json()

    assert created["consent_granted"] is True
    assert created["diagnosis_status"] == "self_reported"
    assert "acne" in created["symptoms"]

    # 2. Retrieve health profile
    get_response = client.get(
        "/api/v1/health-profile/me",
        headers=headers,
    )

    assert get_response.status_code == 200

    # 3. Update selected fields
    update_response = client.patch(
        "/api/v1/health-profile/me",
        headers=headers,
        json={
            "symptoms": ["irregular_periods"],
        },
    )

    assert update_response.status_code == 200

    updated = update_response.json()

    assert updated["symptoms"] == ["irregular_periods"]

    # Unmodified fields should remain unchanged
    assert updated["diagnosis_status"] == "self_reported"
    assert updated["menstrual_pattern"] == "irregular"

    # 4. Revoke consent
    revoke_response = client.delete(
        "/api/v1/health-profile/me/consent",
        headers=headers,
    )

    assert revoke_response.status_code == 204

    # 5. Verify inaccessible after consent withdrawal
    final_response = client.get(
        "/api/v1/health-profile/me",
        headers=headers,
    )

    assert final_response.status_code == 404


def test_health_profile_requires_authentication():

    response = client.get(
        "/api/v1/health-profile/me"
    )

    assert response.status_code in (401, 403)


def test_invalid_diagnosis_status():

    headers = create_authenticated_user()

    response = client.put(
        "/api/v1/health-profile/me",
        headers=headers,
        json={
            "consent_to_store": True,
            "diagnosis_status": "automatically_diagnosed",
        },
    )

    assert response.status_code == 422


def test_invalid_symptom():

    headers = create_authenticated_user()

    response = client.put(
        "/api/v1/health-profile/me",
        headers=headers,
        json={
            "consent_to_store": True,
            "symptoms": ["unknown_symptom"],
        },
    )

    assert response.status_code == 422
