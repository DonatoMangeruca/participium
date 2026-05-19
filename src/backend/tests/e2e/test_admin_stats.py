from __future__ import annotations
import pytest
import os
from participium import create_app
from participium.database import get_session, close_connection, open_connection, create_all
from participium.database.seed import seed_demo_data, seed_reference_data
from participium.models.user import User
from participium.models.enums import Role, ReportStatus
from participium.models.category import Category
from participium.models.report import Report
from participium.config.settings import Settings

@pytest.fixture
def application_with_data(tmp_path, monkeypatch):
    db_path = tmp_path / "test_stats.db"
    database_url = f"sqlite:///{db_path.as_posix()}"
    monkeypatch.setenv("DATABASE_URL", database_url)
    monkeypatch.setenv("AUTO_INIT_DB", "true")
    
    settings = Settings.from_env()
    settings.media_root = tmp_path / "media"
    settings.media_root.mkdir(parents=True, exist_ok=True)
    settings.auto_init_db = True
    
    # Setup database for this specific test file
    open_connection()
    create_all()
    session = get_session()
    seed_reference_data(session)
    seed_demo_data(session, settings.media_root)
    session.commit()
    
    app = create_app(settings)
    app.config.update(TESTING=True)
    yield app
    close_connection()

@pytest.fixture
def client_with_data(application_with_data):
    return application_with_data.test_client()

@pytest.mark.e2e
def test_admin_stats_unauthorized(client_with_data):
    response = client_with_data.get("/api/v1/admin/stats")
    assert response.status_code == 401

@pytest.mark.e2e
def test_admin_stats_access_denied_for_citizen(client_with_data):
    login_res = client_with_data.post("/api/v1/auth/login", json={
        "identifier": "citizen",
        "password": "Citizen123!"
    })
    assert login_res.status_code == 200
    
    response = client_with_data.get("/api/v1/admin/stats")
    assert response.status_code == 403

@pytest.mark.e2e
def test_admin_stats_basic(client_with_data):
    login_res = client_with_data.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })
    assert login_res.status_code == 200
    
    response = client_with_data.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert "reports_by_status" in data
    assert "reports_by_type" in data
    assert "reports_by_reporter" in data
    assert "top_1_percent_by_type" in data
    assert "top_5_percent_by_type" in data

@pytest.mark.e2e
def test_admin_stats_advanced(client_with_data, application_with_data):
    client_with_data.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })

    with application_with_data.app_context():
        session = get_session()
        cat = session.query(Category).first()
        deleted_report = Report(
            title="Old Report",
            description="From deleted user",
            latitude=0, longitude=0,
            status=ReportStatus.PENDING_APPROVAL,
            category_id=cat.id,
            reporter_id=None
        )
        session.add(deleted_report)
        session.commit()
    
    response = client_with_data.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert "Deleted Citizen" in str(data["reports_by_reporter"])

@pytest.mark.e2e
def test_admin_stats_top_percent(client_with_data, application_with_data):
    client_with_data.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })

    with application_with_data.app_context():
        session = get_session()
        cat = session.query(Category).first()
        for i in range(10):
            u = User(
                username=f"top-user-{i}",
                first_name="F", last_name="L",
                email=f"top-{i}@example.com",
                password_hash="h",
                role=Role.CITIZEN,
                is_active=True, is_email_verified=True
            )
            session.add(u)
            session.flush()
            r = Report(
                title=f"Report {i}",
                description="desc",
                latitude=0, longitude=0,
                status=ReportStatus.RESOLVED,
                category_id=cat.id,
                reporter_id=u.id
            )
            session.add(r)
        session.commit()

    response = client_with_data.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert data["top_1_percent_by_type"] != {}
    assert data["top_5_percent_by_type"] != {}

@pytest.mark.e2e
def test_public_stats(client_with_data):
    response = client_with_data.get("/api/v1/stats/public")
    assert response.status_code == 200
    data = response.get_json()
    assert "total_reports" in data
    assert "reports_by_category" in data
    assert "trends" in data
    
    for g in ["week", "month", "day"]:
        response = client_with_data.get(f"/api/v1/stats/public?granularity={g}")
        assert response.status_code == 200
        data = response.get_json()
        if data["total_reports"] > 0:
            assert len(data["trends"]) > 0

@pytest.mark.e2e
def test_admin_stats_empty(client_with_data, application_with_data):
    client_with_data.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })

    with application_with_data.app_context():
        session = get_session()
        session.query(Report).delete()
        session.commit()

    response = client_with_data.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert data["reports_by_status"] == {}
    assert data["top_1_percent_by_type"] == {}
