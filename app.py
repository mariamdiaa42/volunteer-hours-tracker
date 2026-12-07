
import os
import sqlite3
from datetime import UTC, datetime
from functools import wraps

from flask import (
    Flask,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash


BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "volunteer_tracker.db")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'volunteer'
        )
        """
    )

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            organization TEXT NOT NULL,
            activity_date TEXT NOT NULL,
            hours REAL NOT NULL CHECK(hours > 0 AND hours <= 24),
            description TEXT,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )

    db.commit()


@app.before_request
def load_user():
    user_id = session.get("user_id")
    g.user = None

    if user_id is not None:
        g.user = get_db().execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()


def login_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            flash("Please log in first.", "error")
            return redirect(url_for("login"))

        return view(**kwargs)

    return wrapped_view


def admin_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            flash("Please log in first.", "error")
            return redirect(url_for("login"))

        if g.user["role"] != "admin":
            flash("This page is for administrators only.", "error")
            return redirect(url_for("dashboard"))

        return view(**kwargs)

    return wrapped_view


@app.route("/")
def index():
    if g.user:
        return redirect(url_for("dashboard"))

    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please fill in all required fields.", "error")
            return render_template("register.html")

        db = get_db()

        try:
            cursor = db.execute(
                """
                INSERT INTO users (name, email, password_hash, role)
                VALUES (?, ?, ?, 'volunteer')
                """,
                (name, email, generate_password_hash(password)),
            )
            db.commit()

            session.clear()
            session["user_id"] = cursor.lastrowid

            flash("Account created successfully.", "success")
            return redirect(url_for("dashboard"))

        except sqlite3.IntegrityError:
            flash("This email is already registered.", "error")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = get_db().execute(
            "SELECT * FROM users WHERE email = ?",
            (email,),
        ).fetchone()

        if user is None or not check_password_hash(
            user["password_hash"], password
        ):
            flash("Incorrect email or password.", "error")
            return render_template("login.html")

        session.clear()
        session["user_id"] = user["id"]

        flash("Logged in successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()

    activities = db.execute(
        """
        SELECT *
        FROM activities
        WHERE user_id = ?
        ORDER BY created_at DESC
        """,
        (g.user["id"],),
    ).fetchall()

    totals = db.execute(
        """
        SELECT
            COALESCE(
                SUM(CASE WHEN status = 'Approved'
                    THEN hours ELSE 0 END), 0
            ) AS approved_hours,
            COALESCE(
                SUM(CASE WHEN status = 'Pending'
                    THEN hours ELSE 0 END), 0
            ) AS pending_hours,
            COUNT(*) AS activities_count
        FROM activities
        WHERE user_id = ?
        """,
        (g.user["id"],),
    ).fetchone()

    return render_template(
        "dashboard.html",
        activities=activities,
        totals=totals,
    )


@app.route("/activities/new", methods=["GET", "POST"])
@login_required
def new_activity():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        organization = request.form.get("organization", "").strip()
        activity_date = request.form.get("activity_date", "").strip()
        description = request.form.get("description", "").strip()

        try:
            hours = float(request.form.get("hours", "0"))
        except (TypeError, ValueError):
            hours = 0

        if not title or not organization or not activity_date:
            flash("Please fill in all required fields.", "error")
            return render_template("new_activity.html")

        if not 0 < hours <= 24:
            flash(
                "Hours must be greater than 0 and at most 24.",
                "error",
            )
            return render_template("new_activity.html")

        db = get_db()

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
            VALUES (?, ?, ?, ?, ?, ?, 'Pending', ?)
            """,
            (
                g.user["id"],
                title,
                organization,
                activity_date,
                hours,
                description,
                datetime.now(UTC).isoformat(),
            ),
        )

        db.commit()

        flash("Activity submitted successfully.", "success")
        return redirect(url_for("dashboard"))

    return render_template("new_activity.html")


@app.route("/admin")
@admin_required
def admin():
    activities = get_db().execute(
        """
        SELECT
            activities.*,
            users.name AS user_name,
            users.email AS user_email
        FROM activities
        JOIN users ON activities.user_id = users.id
        ORDER BY activities.created_at DESC
        """
    ).fetchall()

    return render_template("admin.html", activities=activities)


@app.route(
    "/admin/activity/<int:activity_id>/<action>",
    methods=["POST"],
)
@admin_required
def update_activity(activity_id, action):
    if action not in ("approve", "reject"):
        flash("Invalid action.", "error")
        return redirect(url_for("admin"))

    status = "Approved" if action == "approve" else "Rejected"

    db = get_db()

    activity = db.execute(
        "SELECT id FROM activities WHERE id = ?",
        (activity_id,),
    ).fetchone()

    if activity is None:
        flash("Activity not found.", "error")
        return redirect(url_for("admin"))

    db.execute(
        "UPDATE activities SET status = ? WHERE id = ?",
        (status, activity_id),
    )
    db.commit()

    flash(
        f"Activity {status.lower()} successfully.",
        "success",
    )
    return redirect(url_for("admin"))


@app.route("/health")
def health():
    return {"status": "ok"}


with app.app_context():
    init_db()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)






