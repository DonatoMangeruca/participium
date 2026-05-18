import pytest

from participium import create_app
from participium.database import get_session, close_connection

@pytest.fixture
def application(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    monkeypatch.setenv("AUTO_INIT_DB","true")
    monkeypatch.setenv("BOOTSTRAP_REFERENCE_DATA", "false")
    monkeypatch.setenv("BOOTSTRAP_DEMO_DATA", "false")

    application = create_app()
    application.config.update(TESTING=True)
    return application

@pytest.fixture
def session(application):
    with application.app_context():
        try: yield get_session()
        finally: close_connection()

@pytest.fixture
def client(application):
    return application.test_client()