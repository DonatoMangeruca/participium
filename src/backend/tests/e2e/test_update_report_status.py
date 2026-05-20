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
