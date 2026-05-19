from __future__ import annotations
import pytest
from participium.models.user import User
from participium.models.enums import Role, ReportStatus
from participium.models.category import Category
from participium.models.report import Report
from participium.core.security import hash_password
from participium.database import get_session

@pytest.mark.e2e
def test_admin_stats_unauthorized(client):
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 401

@pytest.mark.e2e
def test_admin_stats_access_denied_for_citizen(client, application):
    # Login as demo citizen
    login_res = client.post("/api/v1/auth/login", json={
        "identifier": "citizen",
        "password": "Citizen123!"
    })
    assert login_res.status_code == 200
    
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 403

@pytest.mark.e2e
def test_admin_stats_basic(client, application):
    # Login as demo admin
    login_res = client.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })
    assert login_res.status_code == 200
    
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert "reports_by_status" in data
    assert "reports_by_type" in data
    assert "reports_by_reporter" in data
    assert "top_1_percent_by_type" in data
    assert "top_5_percent_by_type" in data

@pytest.mark.e2e
def test_admin_stats_advanced(client, application):
    # Login as demo admin
    client.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })

    with application.app_context():
        session = get_session()
        cat = session.query(Category).first()
        
        # 1. Report with no reporter (simulating deleted citizen)
        deleted_report = Report(
            title="Old Report",
            description="From deleted user",
            latitude=0,
            longitude=0,
            status=ReportStatus.PENDING_APPROVAL,
            category_id=cat.id,
            reporter_id=None
        )
        session.add(deleted_report)
        session.commit()
    
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert "Deleted Citizen" in str(data["reports_by_reporter"])

@pytest.mark.e2e
def test_admin_stats_top_percent(client, application):
    # Login as demo admin
    client.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })

    with application.app_context():
        session = get_session()
        cat = session.query(Category).first()
        
        # Create 100 users with 1 report each to test percent logic
        # Actually, let's just create a few and ensure they are top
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

    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert data["top_1_percent_by_type"] != {}
    assert data["top_5_percent_by_type"] != {}

@pytest.mark.e2e
def test_public_stats(client, application):
    response = client.get("/api/v1/stats/public")
    assert response.status_code == 200
    data = response.get_json()
    assert "total_reports" in data
    assert "reports_by_category" in data
    assert "trends" in data
    
    # Test different granularities
    # We need at least one public report for these lines to be covered
    for g in ["week", "month", "day"]:
        response = client.get(f"/api/v1/stats/public?granularity={g}")
        assert response.status_code == 200
        data = response.get_json()
        assert "trends" in data
        # If there are reports, trends should not be empty
        if data["total_reports"] > 0:
            assert len(data["trends"]) > 0

@pytest.mark.e2e
def test_admin_stats_empty(client, application):
    # Login as demo admin
    client.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })

    with application.app_context():
        session = get_session()
        # Wipe all reports for this test
        session.query(Report).delete()
        session.commit()

    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert data["reports_by_status"] == {}
    assert data["top_1_percent_by_type"] == {}
