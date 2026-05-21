from participium.models.enums import Role, ReportStatus
from participium.config.constants import PUBLIC_VISIBLE_STATUSES
from tests.e2e.fixtures import client, application, session

def test_reference_data_api(client):
    response = client.get("/api/v1/meta/reference-data")
    assert response.status_code == 200

    data = response.get_json()

    assert data == {
        "roles" : [role.value for role in Role],
        "report_statuses": [status.value for status in ReportStatus],
        "public_report_statuses": [status.value for status in PUBLIC_VISIBLE_STATUSES],
    }