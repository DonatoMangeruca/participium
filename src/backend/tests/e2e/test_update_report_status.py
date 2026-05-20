from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role, ReportStatus
from participium.models.category import Category
from participium.models.report import Report
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_update_report_status_unauthorized(client: FlaskClient):
    response = client.post("/api/v1/operator/reports/1/status", json={"status": "Assigned"})
    assert response.status_code == 401

@pytest.mark.e2e
def test_update_report_status_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_status",
        first_name="Citizen",
        last_name="Status",
        email="citizen_status@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_status", "password": "password"})
    
    response = client.post("/api/v1/operator/reports/1/status", json={"status": "Assigned"})
    assert response.status_code == 403

@pytest.mark.e2e
def test_update_report_status_not_found(client: FlaskClient, session):
    admin = User(
        username="admin_status_1",
        first_name="Admin",
        last_name="Status",
        email="admin_status1@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_status_1", "password": "password"})
    
    response = client.post("/api/v1/operator/reports/9999/status", json={"status": "Assigned"})
    assert response.status_code == 404

@pytest.mark.e2e
def test_update_report_status_invalid_status(client: FlaskClient, session):
    admin = User(
        username="admin_status_2",
        first_name="Admin",
        last_name="Status",
        email="admin_status2@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    cat = Category(name="Test Category", is_active=True)
    session.add(admin)
    session.add(cat)
    session.commit()
    
    report = Report(
        title="Test Report",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_status_2", "password": "password"})
    
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "InvalidStatus"})
    assert response.status_code == 400
    assert "Invalid report status" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_missing_rejection_note(client: FlaskClient, session):
    admin = User(
        username="admin_status_3",
        first_name="Admin",
        last_name="Status",
        email="admin_status3@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    cat = Category(name="Test Category", is_active=True)
    session.add(admin)
    session.add(cat)
    session.commit()
    
    report = Report(
        title="Test Report",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_status_3", "password": "password"})
    
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "Rejected"})
    assert response.status_code == 400
    assert "Rejection reason is required" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_invalid_transition(client: FlaskClient, session):
    admin = User(
        username="admin_status_4",
        first_name="Admin",
        last_name="Status",
        email="admin_status4@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    cat = Category(name="Test Category", is_active=True)
    session.add(admin)
    session.add(cat)
    session.commit()
    
    report = Report(
        title="Test Report",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat.id,
        status=ReportStatus.RESOLVED # Cannot move from Resolved
    )
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_status_4", "password": "password"})
    
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "In Progress"})
    assert response.status_code == 400
    assert "not allowed" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_operator_cross_category(client: FlaskClient, session):
    cat1 = Category(name="Cat 1", is_active=True)
    cat2 = Category(name="Cat 2", is_active=True)
    session.add(cat1)
    session.add(cat2)
    session.commit()
    
    operator = User(
        username="op_status_1",
        first_name="Op",
        last_name="One",
        email="op1@test.com",
        password_hash=hash_password("password"),
        role=Role.OPERATOR,
        category_id=cat1.id,
        is_email_verified=True
    )
    report = Report(
        title="Report in Cat 2",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat2.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(operator)
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "op_status_1", "password": "password"})
    
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "Assigned"})
    assert response.status_code == 403
    assert "does not belong to your category" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_success_operator(client: FlaskClient, session):
    cat = Category(name="Test Category", is_active=True)
    session.add(cat)
    session.commit()
    
    operator = User(
        username="op_status_2",
        first_name="Op",
        last_name="Two",
        email="op2@test.com",
        password_hash=hash_password("password"),
        role=Role.OPERATOR,
        category_id=cat.id,
        is_email_verified=True
    )
    report = Report(
        title="Valid Report",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(operator)
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "op_status_2", "password": "password"})
    
    # 1. Pending -> Assigned
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "Assigned"})
    assert response.status_code == 200
    assert response.get_json()["status"] == "Assigned"
    
    # 2. Assigned -> In Progress
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "In Progress"})
    assert response.status_code == 200
    assert response.get_json()["status"] == "In Progress"

@pytest.mark.e2e
def test_update_report_status_success_admin_rejection(client: FlaskClient, session):
    admin = User(
        username="admin_status_5",
        first_name="Admin",
        last_name="Status",
        email="admin_status5@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    cat = Category(name="Test Category", is_active=True)
    session.add(admin)
    session.add(cat)
    session.commit()
    
    report = Report(
        title="To Be Rejected",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_status_5", "password": "password"})
    
    # Pending -> Rejected with note
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={
        "status": "Rejected",
        "note": "Spam report"
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "Rejected"
    assert data["rejection_reason"] == "Spam report"

@pytest.mark.e2e
def test_assign_report_success(client: FlaskClient, session):
    cat = Category(name="Test Category", is_active=True)
    session.add(cat)
    session.commit()

    operator = User(
        username="op_assign",
        first_name="Op",
        last_name="Assign",
        email="op_assign@test.com",
        password_hash=hash_password("password"),
        role=Role.OPERATOR,
        category_id=cat.id,
        is_email_verified=True
    )
    report = Report(
        title="To Be Assigned",
        description="Desc",
        latitude=0, longitude=0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(operator)
    session.add(report)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "op_assign", "password": "password"})
    
    response = client.post(f"/api/v1/operator/reports/{report.id}/assign")
    assert response.status_code == 200
    assert response.get_json()["status"] == "Assigned"
