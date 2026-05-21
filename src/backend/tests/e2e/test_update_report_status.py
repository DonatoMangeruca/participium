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
def test_update_report_status_api_success_operator(client: FlaskClient, session):
    """
    Test that an authorized operator can successfully update a report status
    within their assigned category.
    """
    # Arrange: Create a category, an operator for that category, and a pending report.
    cat = Category(name="Success Category", is_active=True)
    session.add(cat)
    session.commit()
    
    operator = User(
        username="op_success",
        first_name="Operator",
        last_name="Success",
        email="op_success@test.com",
        password_hash=hash_password("password"),
        role=Role.OPERATOR,
        category_id=cat.id,
        is_email_verified=True
    )
    report = Report(
        title="Valid Report",
        description="A valid report description.",
        latitude=45.0, longitude=7.0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(operator)
    session.add(report)
    session.commit()

    # Act: Log in as the operator and update the report status to 'Assigned'.
    client.post("/api/v1/auth/login", json={"identifier": "op_success", "password": "password"})
    response = client.post(
        f"/api/v1/operator/reports/{report.id}/status", 
        json={"status": "Assigned"}
    )
    
    # Assert: Verify the response status code and the updated report status.
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "Assigned"
    assert data["id"] == report.id

@pytest.mark.e2e
def test_update_report_status_api_success_admin_with_note(client: FlaskClient, session):
    """
    Test that an administrator can successfully update a report status
    and provide an optional note (e.g., for rejection).
    """
    # Arrange: Create an admin and a report in any category.
    cat = Category(name="Admin Category", is_active=True)
    session.add(cat)
    session.commit()
    
    admin = User(
        username="admin_success",
        first_name="Admin",
        last_name="Success",
        email="admin_success@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    report = Report(
        title="Report to Reject",
        description="This report will be rejected.",
        latitude=45.0, longitude=7.0,
        category_id=cat.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add(admin)
    session.add(report)
    session.commit()

    # Act: Log in as admin and reject the report with a note.
    client.post("/api/v1/auth/login", json={"identifier": "admin_success", "password": "password"})
    response = client.post(
        f"/api/v1/operator/reports/{report.id}/status", 
        json={"status": "Rejected", "note": "Duplicate report."}
    )
    
    # Assert: Verify the response and that the rejection reason is stored.
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "Rejected"
    assert data["rejection_reason"] == "Duplicate report."

@pytest.mark.e2e
def test_update_report_status_api_unauthorized(client: FlaskClient):
    """
    Test that an unauthenticated user cannot update a report status.
    """
    # Act: Attempt to update status without logging in.
    response = client.post("/api/v1/operator/reports/1/status", json={"status": "Assigned"})
    
    # Assert: Verify 401 Unauthorized response.
    assert response.status_code == 401

@pytest.mark.e2e
def test_update_report_status_api_forbidden_citizen(client: FlaskClient, session):
    """
    Test that a user with the Citizen role cannot update a report status.
    """
    # Arrange: Create a citizen user.
    citizen = User(
        username="citizen_test",
        first_name="Citizen",
        last_name="Test",
        email="citizen_test@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    # Act: Log in as citizen and attempt to update status.
    client.post("/api/v1/auth/login", json={"identifier": "citizen_test", "password": "password"})
    response = client.post("/api/v1/operator/reports/1/status", json={"status": "Assigned"})
    
    # Assert: Verify 403 Forbidden response.
    assert response.status_code == 403

@pytest.mark.e2e
def test_update_report_status_api_forbidden_cross_category(client: FlaskClient, session):
    """
    Test that an operator cannot update a report that belongs to a different category.
    """
    # Arrange: Create two categories, an operator for cat1, and a report in cat2.
    cat1 = Category(name="Cat 1", is_active=True)
    cat2 = Category(name="Cat 2", is_active=True)
    session.add_all([cat1, cat2])
    session.commit()
    
    operator = User(
        username="op_cross",
        first_name="Op",
        last_name="Cross",
        email="op_cross@test.com",
        password_hash=hash_password("password"),
        role=Role.OPERATOR,
        category_id=cat1.id,
        is_email_verified=True
    )
    report = Report(
        title="Cross Report",
        description="Report in Cat 2",
        latitude=0, longitude=0,
        category_id=cat2.id,
        status=ReportStatus.PENDING_APPROVAL
    )
    session.add_all([operator, report])
    session.commit()

    # Act: Log in as op1 and attempt to update report in cat2.
    client.post("/api/v1/auth/login", json={"identifier": "op_cross", "password": "password"})
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "Assigned"})
    
    # Assert: Verify 403 Forbidden response.
    assert response.status_code == 403
    assert "does not belong to your category" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_api_not_found(client: FlaskClient, session):
    """
    Test that updating the status of a non-existent report returns a 404 error.
    """
    # Arrange: Create an admin user to bypass role checks.
    admin = User(
        username="admin_notfound",
        first_name="Admin",
        last_name="Test",
        email="admin_notfound@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    # Act: Log in and attempt to update a non-existent report.
    client.post("/api/v1/auth/login", json={"identifier": "admin_notfound", "password": "password"})
    response = client.post("/api/v1/operator/reports/9999/status", json={"status": "Assigned"})
    
    # Assert: Verify 404 Not Found response.
    assert response.status_code == 404
    assert "Report not found" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_api_invalid_status(client: FlaskClient, session):
    """
    Test that providing an invalid status value returns a 400 error.
    """
    # Arrange: Create an admin and a report.
    cat = Category(name="Invalid Status Cat", is_active=True)
    session.add(cat)
    session.commit()
    
    admin = User(
        username="admin_invalid",
        first_name="Admin",
        last_name="Invalid",
        email="admin_invalid@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    report = Report(
        title="Valid Report", category_id=cat.id, status=ReportStatus.PENDING_APPROVAL,
        latitude=0, longitude=0, description="Desc"
    )
    session.add_all([admin, report])
    session.commit()

    # Act: Log in and attempt to update with an invalid status string.
    client.post("/api/v1/auth/login", json={"identifier": "admin_invalid", "password": "password"})
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "NonExistentStatus"})
    
    # Assert: Verify 400 Bad Request response.
    assert response.status_code == 400
    assert "Invalid report status" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_api_missing_rejection_note(client: FlaskClient, session):
    """
    Test that rejecting a report without providing a note returns a 400 error.
    """
    # Arrange: Create an admin and a report.
    cat = Category(name="Missing Note Cat", is_active=True)
    session.add(cat)
    session.commit()
    
    admin = User(
        username="admin_missing_note",
        first_name="Admin",
        last_name="Note",
        email="admin_missing_note@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    report = Report(
        title="Report to Reject", category_id=cat.id, status=ReportStatus.PENDING_APPROVAL,
        latitude=0, longitude=0, description="Desc"
    )
    session.add_all([admin, report])
    session.commit()

    # Act: Log in and attempt to reject without a note.
    client.post("/api/v1/auth/login", json={"identifier": "admin_missing_note", "password": "password"})
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "Rejected"})
    
    # Assert: Verify 400 Bad Request response.
    assert response.status_code == 400
    assert "Rejection reason is required" in response.get_json()["error"]

@pytest.mark.e2e
def test_update_report_status_api_invalid_transition(client: FlaskClient, session):
    """
    Test that an invalid status transition (e.g., from Resolved back to In Progress)
    returns a 400 error.
    """
    # Arrange: Create an admin and a resolved report.
    cat = Category(name="Invalid Trans Cat", is_active=True)
    session.add(cat)
    session.commit()
    
    admin = User(
        username="admin_invalid_trans",
        first_name="Admin",
        last_name="Trans",
        email="admin_invalid_trans@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    report = Report(
        title="Resolved Report", category_id=cat.id, status=ReportStatus.RESOLVED,
        latitude=0, longitude=0, description="Desc"
    )
    session.add_all([admin, report])
    session.commit()

    # Act: Log in and attempt an invalid transition.
    client.post("/api/v1/auth/login", json={"identifier": "admin_invalid_trans", "password": "password"})
    response = client.post(f"/api/v1/operator/reports/{report.id}/status", json={"status": "In Progress"})
    
    # Assert: Verify 400 Bad Request response.
    assert response.status_code == 400
    assert "not allowed" in response.get_json()["error"]
