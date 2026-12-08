import os
import tempfile

import app as app_module


def before_scenario(context, scenario):
    context.temp_dir = tempfile.TemporaryDirectory()
    context.original_database = app_module.DATABASE

    app_module.DATABASE = os.path.join(
        context.temp_dir.name,
        "behave_test.db",
    )

    app_module.app.config.update(
        TESTING=True,
        SECRET_KEY="behave-test-secret",
    )

    with app_module.app.app_context():
        app_module.init_db()

    context.client = app_module.app.test_client()
    context.response = None


def after_scenario(context, scenario):
    app_module.DATABASE = context.original_database
    context.temp_dir.cleanup()