
import os
import sqlite3
from datetime import datetime, timezone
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
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "change-this-secret-before-production",
)


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'volunteer'
        );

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
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
        """
    )
    db.commit()
    db.close()


@app.before_request
def load_user():
    g.user = None
    if session.get("user_id"):
        g.user = get_db().execute(
            "SELECT id, name, email, role FROM users WHERE id = ?",
            (session["user_id"],),
        ).fetchone()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not g.user:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not g.user:
            return redirect(url_for("login"))

        if g.user["role"] != "admin":
            flash("This page is for administrators only.", "danger")
            return redirect(url_for("dashboard"))

        return view(*args, **kwargs)

    return wrapped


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

        if not name or not email or len(password) < 8:
            flash(
                "Enter your name, a valid email, and a password "
                "of at least 8 characters.",
                "danger",
            )
            return render_template("register.html")

        try:
            db = get_db()
            cur = db.execute(
                """
                INSERT INTO users(name, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (name, email, generate_password_hash(password)),
            )
            db.commit()
            session["user_id"] = cur.lastrowid
            flash("Account created. Welcome!", "success")
            return redirect(url_for("dashboard"))

        except sqlite3.IntegrityError:
            flash("That email is already registered.", "danger")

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

        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            flash("You are now logged in.", "success")
            return redirect(url_for("dashboard"))

        flash("Email or password is incorrect.", "danger")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))


@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()

    activities = db.execute(
        """
        SELECT * FROM activities
        WHERE user_id = ?
        ORDER BY activity_date DESC, id DESC
        """,
        (g.user["id"],),
    ).fetchall()

    totals = db.execute(
        """
        SELECT
            COALESCE(
                SUM(CASE WHEN status='Approved' THEN hours ELSE 0 END),
                0
            ) AS approved,
            COALESCE(
                SUM(CASE WHEN status='Pending' THEN hours ELSE 0 END),
                0
            ) AS pending,
            COUNT(*) AS count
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
        activity_date = request.form.get("activity_date", "")
        description = request.form.get("description", "").strip()

        try:
            hours = float(request.form.get("hours", "0"))
        except ValueError:
            hours = 0

        if (
            not title
            or not organization
            or not activity_date
            or not (0 < hours <= 24)
        ):
            flash(
                "Complete all required fields. Hours must be greater "
                "than 0 and no more than 24.",
                "danger",
            )
            return render_template("activity_form.html")

        get_db().execute(
            """
            INSERT INTO activities(
                user_id, title, organization, activity_date,
                hours, description, status, created_at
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
                datetime.now(timezone.utc).isoformat(),
            ),
        )

        get_db().commit()
        flash(
            "Your volunteer activity was submitted for review.",
            "success",
        )
        return redirect(url_for("dashboard"))

    return render_template("activity_form.html")


@app.route("/admin")
@admin_required
def admin():
    activities = get_db().execute(
        """
        SELECT
            activities.*,
            users.name AS volunteer_name,
            users.email AS volunteer_email
        FROM activities
        JOIN users ON users.id = activities.user_id
        ORDER BY
            CASE status WHEN 'Pending' THEN 0 ELSE 1 END,
            activity_date DESC
        """
    ).fetchall()

    return render_template("admin.html", activities=activities)


@app.route(
    "/admin/activity/<int:activity_id>/<action>",
    methods=["POST"],
)
@admin_required
def review_activity(activity_id, action):
    if action not in ("approve", "reject"):
        flash("Invalid review action.", "danger")
        return redirect(url_for("admin"))

    status = "Approved" if action == "approve" else "Rejected"

    cur = get_db().execute(
        "UPDATE activities SET status = ? WHERE id = ?",
        (status, activity_id),
    )
    get_db().commit()

    if cur.rowcount:
        flash(f"Activity {status.lower()}.", "success")
    else:
        flash("Activity not found.", "danger")

    return redirect(url_for("admin"))


@app.route("/health")
def health():
    return {"status": "ok"}, 200


init_db()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=True,
    )



