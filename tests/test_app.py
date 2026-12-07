
import sqlite3

import pytest
from werkzeug.security import generate_password_hash

import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    database_path = tmp_path / "test_database.db"

    monkeypatch.setattr(
        app_module,
        "DATABASE",
        str(database_path),
    )

    app_module.app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret-key",
    )

    with app_module.app.app_context():
        app_module.init_db()

    with app_module.app.test_client() as test_client:
        yield test_client


def create_user(
    name,
    email,
    password,
    role="volunteer",
):
    with app_module.app.app_context():
        db = app_module.get_db()

        cursor = db.execute(
            """
            INSERT INTO users (name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                email,
                generate_password_hash(password),
                role,
            ),
        )

        db.commit()
        return cursor.lastrowid


def create_activity(user_id, status="Pending"):
    with app_module.app.app_context():
        db = app_module.get_db()

        cursor = db.execute(
            """
            INSERT INTO activities (
                user_id,
                title,
                organization,
                activity_date,
                hours,
                description,
                status,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                "Tree Planting",
                "Green Organization",
                "2026-12-01",
                3,
                "Planting trees",
                status,
                "2026-12-01T10:00:00+00:00",
            ),
        )

        db.commit()
        return cursor.lastrowid


def get_activity(activity_id):
    with app_module.app.app_context():
        return app_module.get_db().execute(
            "SELECT * FROM activities WHERE id = ?",
            (activity_id,),
        ).fetchone()


def login_volunteer(client):
    create_user(
        "Test Volunteer",
        "volunteer@test.com",
        "password123",
    )

    return client.post(
        "/login",
        data={
            "email": "volunteer@test.com",
            "password": "password123",
        },
    )


def login_admin(client):
    create_user(
        "Test Admin",
        "admin@test.com",
        "password123",
        role="admin",
    )

    return client.post(
        "/login",
        data={
            "email": "admin@test.com",
            "password": "password123",
        },
    )


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_register_success(client):
    response = client.post(
        "/register",
        data={
            "name": "New Volunteer",
            "email": "new@test.com",
            "password": "password123",
        },
    )

    assert response.status_code == 302

    with app_module.app.app_context():
        user = app_module.get_db().execute(
            "SELECT * FROM users WHERE email = ?",
            ("new@test.com",),
        ).fetchone()

    assert user is not None


def test_register_missing_fields(client):
    response = client.post(
        "/register",
        data={
            "name": "",
            "email": "",
            "password": "",
        },
    )

    assert response.status_code == 200


def test_register_duplicate_email(client):
    create_user(
        "First User",
        "duplicate@test.com",
        "password123",
    )

    response = client.post(
        "/register",
        data={
            "name": "Second User",
            "email": "duplicate@test.com",
            "password": "password123",
        },
    )

    assert response.status_code == 200


def test_login_success(client):
    create_user(
        "Test Volunteer",
        "login@test.com",
        "password123",
    )

    response = client.post(
        "/login",
        data={
            "email": "login@test.com",
            "password": "password123",
        },
    )

    assert response.status_code == 302


def test_login_invalid_password(client):
    create_user(
        "Test Volunteer",
        "login@test.com",
        "password123",
    )

    response = client.post(
        "/login",
        data={
            "email": "login@test.com",
            "password": "wrongpassword",
        },
    )

    assert response.status_code == 200


def test_login_unknown_email(client):
    response = client.post(
        "/login",
        data={
            "email": "unknown@test.com",
            "password": "password123",
        },
    )

    assert response.status_code == 200


def test_dashboard_requires_login(client):
    response = client.get(
        "/dashboard",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Please log in first." in response.data


def test_volunteer_dashboard(client):
    login_volunteer(client)

    response = client.get("/dashboard")

    # The dashboard template must use the totals field names
    # returned by the dashboard route.
    assert response.status_code == 200


def test_logout(client):
    login_volunteer(client)

    response = client.get("/logout")

    assert response.status_code == 302


def test_new_activity_page(client):
    login_volunteer(client)

    response = client.get("/activities/new")

    assert response.status_code == 200


def test_submit_activity_success(client):
    login_volunteer(client)

    response = client.post(
        "/activities/new",
        data={
            "title": "Tree Planting",
            "organization": "Green Organization",
            "activity_date": "2026-12-01",
            "hours": "3",
            "description": "Planting trees",
        },
    )

    assert response.status_code == 302

    with app_module.app.app_context():
        activity = app_module.get_db().execute(
            "SELECT * FROM activities"
        ).fetchone()

    assert activity is not None
    assert activity["status"] == "Pending"


def test_submit_activity_invalid_hours(client):
    login_volunteer(client)

    response = client.post(
        "/activities/new",
        data={
            "title": "Tree Planting",
            "organization": "Green Organization",
            "activity_date": "2026-12-01",
            "hours": "30",
            "description": "Planting trees",
        },
    )

    assert response.status_code == 200


def test_submit_activity_zero_hours(client):
    login_volunteer(client)

    response = client.post(
        "/activities/new",
        data={
            "title": "Tree Planting",
            "organization": "Green Organization",
            "activity_date": "2026-12-01",
            "hours": "0",
            "description": "Planting trees",
        },
    )

    assert response.status_code == 200


def test_submit_activity_non_numeric_hours(client):
    login_volunteer(client)

    response = client.post(
        "/activities/new",
        data={
            "title": "Tree Planting",
            "organization": "Green Organization",
            "activity_date": "2026-12-01",
            "hours": "abc",
            "description": "Planting trees",
        },
    )

    assert response.status_code == 200


def test_submit_activity_missing_fields(client):
    login_volunteer(client)

    response = client.post(
        "/activities/new",
        data={
            "title": "",
            "organization": "",
            "activity_date": "",
            "hours": "3",
        },
    )

    assert response.status_code == 200


def test_volunteer_cannot_access_admin(client):
    login_volunteer(client)

    response = client.get(
        "/admin",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"administrators only" in response.data


def test_admin_can_access_admin_page(client):
    login_admin(client)

    response = client.get("/admin")

    assert response.status_code == 200


def test_admin_can_approve_activity(client):
    login_admin(client)

    with app_module.app.app_context():
        user_id = app_module.get_db().execute(
            "SELECT id FROM users WHERE email = ?",
            ("admin@test.com",),
        ).fetchone()["id"]

    activity_id = create_activity(user_id)

    response = client.post(
        f"/admin/activity/{activity_id}/approve",
    )

    assert response.status_code == 302
    assert get_activity(activity_id)["status"] == "Approved"


def test_admin_can_reject_activity(client):
    login_admin(client)

    with app_module.app.app_context():
        user_id = app_module.get_db().execute(
            "SELECT id FROM users WHERE email = ?",
            ("admin@test.com",),
        ).fetchone()["id"]

    activity_id = create_activity(user_id)

    response = client.post(
        f"/admin/activity/{activity_id}/reject",
    )

    assert response.status_code == 302
    assert get_activity(activity_id)["status"] == "Rejected"


def test_admin_invalid_action(client):
    login_admin(client)

    response = client.post(
        "/admin/activity/1/delete",
    )

    assert response.status_code == 302


def test_admin_activity_not_found(client):
    login_admin(client)

    response = client.post(
        "/admin/activity/999/approve",
    )

    assert response.status_code == 302


def test_database_foreign_key_constraint(client):
    with app_module.app.app_context():
        db = app_module.get_db()

        with pytest.raises(sqlite3.IntegrityError):
            db.execute(
                """
                INSERT INTO activities (
                    user_id,
                    title,
                    organization,
                    activity_date,
                    hours,
                    description,
                    status,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    999,
                    "Invalid Activity",
                    "Test Organization",
                    "2026-12-01",
                    2,
                    "",
                    "Pending",
                    "2026-12-01T10:00:00+00:00",
                ),
            )

        db.rollback()
