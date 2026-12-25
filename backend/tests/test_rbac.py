from uuid import uuid4


def register_and_login(client, name="RBAC User"):

    email = f"{uuid4().hex}@example.com"
    password = "Athena-test-password-123"

    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": name,
            "email": email,
            "password": password,
        },
    )

    assert response.status_code == 201

    login = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": password,
        },
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }, email


def set_role(db_session, email, role):

    from sqlalchemy import select

    from app.models.user import User

    user = db_session.scalar(
        select(User).where(User.email == email)
    )

    assert user is not None

    user.role = role
    db_session.commit()
    db_session.refresh(user)

    return user


def test_registration_defaults_to_user(client):

    headers, email = register_and_login(client)

    response = client.get(
        "/api/v1/auth/me",
        headers=headers,
    )

    assert response.status_code == 200
    assert response.json()["role"] == "user"


def test_registration_cannot_assign_admin(client):

    email = f"{uuid4().hex}@example.com"

    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Malicious User",
            "email": email,
            "password": "Athena-test-password-123",
            "role": "admin",
        },
    )

    assert response.status_code == 201

    login = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "Athena-test-password-123",
        },
    )

    token = login.json()["access_token"]

    me = client.get(
        "/api/v1/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert me.status_code == 200
    assert me.json()["role"] == "user"


def test_normal_user_cannot_access_admin(client):

    headers, _ = register_and_login(client)

    response = client.get(
        "/api/v1/admin/me",
        headers=headers,
    )

    assert response.status_code == 403


def test_unauthenticated_user_cannot_access_admin(client):

    response = client.get("/api/v1/admin/me")

    assert response.status_code == 401


def test_admin_access(client, db_session):

    from app.core.roles import UserRole

    headers, email = register_and_login(client)

    set_role(
        db_session,
        email,
        UserRole.ADMIN.value,
    )

    response = client.get(
        "/api/v1/admin/me",
        headers=headers,
    )

    assert response.status_code == 200


def test_user_cannot_upload_documents(client):

    headers, _ = register_and_login(client)

    response = client.post(
        "/api/v1/documents/ingest",
        headers=headers,
        data={
            "title": "Test Document",
        },
        files={
            "file": (
                "test.txt",
                b"Test medical document content",
                "text/plain",
            )
        },
    )

    assert response.status_code == 403


def test_role_changes_take_effect_without_new_login(
    client,
    db_session,
):

    from app.core.roles import UserRole

    headers, email = register_and_login(client)

    denied = client.get(
        "/api/v1/admin/me",
        headers=headers,
    )

    assert denied.status_code == 403

    set_role(
        db_session,
        email,
        UserRole.ADMIN.value,
    )

    allowed = client.get(
        "/api/v1/admin/me",
        headers=headers,
    )

    assert allowed.status_code == 200