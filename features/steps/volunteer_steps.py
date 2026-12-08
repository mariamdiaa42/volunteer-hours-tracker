from behave import given, then, when
from werkzeug.security import generate_password_hash

import app as app_module


def create_user(name, email, password, role="volunteer"):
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


def create_activity(user_id):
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
                "Pending",
                "2026-12-01T10:00:00+00:00",
            ),
        )

        db.commit()
        return cursor.lastrowid


def get_activity_status(activity_id):
    with app_module.app.app_context():
        activity = app_module.get_db().execute(
            "SELECT status FROM activities WHERE id = ?",
            (activity_id,),
        ).fetchone()

        return activity["status"] if activity else None


# Scenario 1: Registration

@given("the visitor opens the registration page")
def step_open_registration(context):
    context.response = context.client.get("/register")
    assert context.response.status_code == 200


@when("the visitor submits valid registration details")
def step_register(context):
    context.response = context.client.post(
        "/register",
        data={
            "name": "BDD Volunteer",
            "email": "bdd.volunteer@test.com",
            "password": "password123",
        },
    )


@then("the volunteer account should be created successfully")
def step_account_created(context):
    assert context.response.status_code == 302
    assert context.response.headers["Location"].endswith("/dashboard")

    with app_module.app.app_context():
        user = app_module.get_db().execute(
            "SELECT * FROM users WHERE email = ?",
            ("bdd.volunteer@test.com",),
        ).fetchone()

    assert user is not None
    assert user["role"] == "volunteer"


# Scenario 2: Login

@given("a registered volunteer account exists")
def step_existing_volunteer(context):
    create_user(
        "Login Volunteer",
        "login@test.com",
        "password123",
    )


@when("the volunteer logs in with valid credentials")
def step_volunteer_login(context):
    context.response = context.client.post(
        "/login",
        data={
            "email": "login@test.com",
            "password": "password123",
        },
    )


@then("the volunteer should be redirected to the dashboard")
def step_login_success(context):
    assert context.response.status_code == 302
    assert context.response.headers["Location"].endswith("/dashboard")


# Scenario 3: Invalid activity hours

@given("a volunteer is logged in")
def step_volunteer_logged_in(context):
    create_user(
        "Test Volunteer",
        "volunteer@test.com",
        "password123",
    )

    response = context.client.post(
        "/login",
        data={
            "email": "volunteer@test.com",
            "password": "password123",
        },
    )

    assert response.status_code == 302


@when("the volunteer submits an activity with zero hours")
def step_submit_invalid_activity(context):
    context.response = context.client.post(
        "/activities/new",
        data={
            "title": "Tree Planting",
            "organization": "Green Organization",
            "activity_date": "2026-12-01",
            "hours": "0",
            "description": "Planting trees",
        },
    )


@then("the activity should be rejected with a validation message")
def step_invalid_hours_rejected(context):
    assert context.response.status_code == 200

    assert (
        b"Hours must be greater than 0 and at most 24."
        in context.response.data
    )


# Scenario 4: Volunteer cannot access admin page

@when("the volunteer opens the admin page")
def step_open_admin_as_volunteer(context):
    context.response = context.client.get("/admin")


@then("access should be redirected to the dashboard")
def step_admin_access_denied(context):
    assert context.response.status_code == 302
    assert context.response.headers["Location"].endswith("/dashboard")


# Scenario 5: Admin approves activity

@given(
    "an admin and a volunteer with a pending activity exist"
)
def step_pending_activity_exists(context):
    volunteer_id = create_user(
        "Activity Volunteer",
        "activity@test.com",
        "password123",
    )

    create_user(
        "Test Admin",
        "admin@test.com",
        "password123",
        role="admin",
    )

    context.activity_id = create_activity(volunteer_id)


@when("the admin approves the pending activity")
def step_admin_approves(context):
    login_response = context.client.post(
        "/login",
        data={
            "email": "admin@test.com",
            "password": "password123",
        },
    )

    assert login_response.status_code == 302

    context.response = context.client.post(
        f"/admin/activity/{context.activity_id}/approve"
    )


@then("the activity status should become Approved")
def step_activity_approved(context):
    assert context.response.status_code == 302

    status = get_activity_status(context.activity_id)

    assert status == "Approved"