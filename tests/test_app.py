
import sqlite3
import pytest
import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    database = tmp_path / "test.db"
    monkeypatch.setattr(app_module, "DATABASE", str(database))

    app_module.app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret"
    )

    app_module.init_db()

    with app_module.app.test_client() as test_client:
        yield test_client


def create_volunteer(client):
    return client.post("/register", data={
        "name": "Test Volunteer",
        "email": "volunteer@test.com",
        "password": "password123"
    })


def create_admin(client):
    create_volunteer(client)

    db = sqlite3.connect(app_module.DATABASE)
    db.execute(
        "UPDATE users SET role = 'admin' WHERE email = ?",
        ("volunteer@test.com",)
    )
    db.commit()
    db.close()


def create_activity(client):
    return client.post("/activities/new", data={
        "title": "Tree Planting",
        "organization": "University",
        "activity_date": "2026-12-07",
        "hours": "3",
        "description": "Planted trees"
    })


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_register_success(client):
    response = create_volunteer(client, )
    assert response.status_code == 302

    with client.session_transaction() as session:
        assert session.get("user_id") is not None


def test_login_success(client):
    create_volunteer(client)
    client.get("/logout")

    response = client.post("/login", data={
        "email": "volunteer@test.com",
        "password": "password123"
    })

    assert response.status_code == 302


def test_dashboard_requires_login(client):
    response = client.get("/dashboard")
    assert response.status_code == 302


def test_activity_submission(client):
    create_volunteer(client)
    response = create_activity(client)

    assert response.status_code == 302

    db = sqlite3.connect(app_module.DATABASE)
    activity = db.execute(
        "SELECT title, hours, status FROM activities"
    ).fetchone()
    db.close()

    assert activity == ("Tree Planting", 3.0, "Pending")


def test_volunteer_cannot_access_admin(client):
    create_volunteer(client)
    response = client.get("/admin")

    assert response.status_code == 302


def test_admin_can_approve_activity(client):
    create_admin(client)
    create_activity(client)

    db = sqlite3.connect(app_module.DATABASE)
    activity_id = db.execute(
        "SELECT id FROM activities"
    ).fetchone()[0]
    db.close()

    response = client.post(
        f"/admin/activity/{activity_id}/approve"
    )

    assert response.status_code == 302

    db = sqlite3.connect(app_module.DATABASE)
    status = db.execute(
        "SELECT status FROM activities WHERE id = ?",
        (activity_id,)
    ).fetchone()[0]
    db.close()

    assert status == "Approved"


def test_admin_can_reject_activity(client):
    create_admin(client)
    create_activity(client)

    db = sqlite3.connect(app_module.DATABASE)
    activity_id = db.execute(
        "SELECT id FROM activities"
    ).fetchone()[0]
    db.close()

    client.post(f"/admin/activity/{activity_id}/reject")

    db = sqlite3.connect(app_module.DATABASE)
    status = db.execute(
        "SELECT status FROM activities WHERE id = ?",
        (activity_id,)
    ).fetchone()[0]
    db.close()

    assert status == "Rejected"


def test_invalid_hours_are_rejected(client):
    create_volunteer(client)

    response = client.post("/activities/new", data={
        "title": "Cleaning",
        "organization": "University",
        "activity_date": "2026-12-07",
        "hours": "30"
    })

    assert response.status_code == 200

    db = sqlite3.connect(app_module.DATABASE)
    count = db.execute(
        "SELECT COUNT(*) FROM activities"
    ).fetchone()[0]
    db.close()

    assert count == 0

