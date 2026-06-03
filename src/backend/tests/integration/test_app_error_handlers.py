import pytest

from participium.app import create_app
from participium.config import Settings
from participium.core.exceptions import DomainError


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")

    settings = Settings(
        app_name="Participium Test",
        debug=False,
        secret_key="test-secret",
        frontend_origin="http://localhost:5173",
        host="127.0.0.1",
        port=5050,
        instance_path=tmp_path,
        media_root=tmp_path / "media",
        mail_backend="memory",
        mail_from="noreply@test.local",
        mail_outbox_dir=tmp_path / "mail",
        smtp_host="localhost",
        smtp_port=1025,
        smtp_username=None,
        smtp_password=None,
        smtp_use_tls=False,
        expose_verification_links=False,
        max_content_length=16 * 1024 * 1024,
        auto_init_db=True,
        bootstrap_reference_data=False,
        bootstrap_demo_data=False,
    )

    return create_app(settings)


def test_domain_error_handler(app):
    @app.get("/test-domain-error")
    def test_domain_error():
        raise DomainError("Errore di dominio", 400)

    response = app.test_client().get("/test-domain-error")

    assert response.status_code == 400
    assert response.get_json() == {"error": "Errore di dominio"}


def test_not_found_error_handler(app):
    response = app.test_client().get("/rotta-che-non-esiste")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Resource not found."}
    
def test_load_current_user_removes_invalid_user_id_from_session(app):
    client = app.test_client()

    with client.session_transaction() as sess:
        sess["user_id"] = 999999

    response = client.get("/api/v1/categories")

    assert response.status_code in [200, 404]

    with client.session_transaction() as sess:
        assert "user_id" not in sess