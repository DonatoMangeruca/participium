from tests.e2e.fixtures import client, application

def test_health_check(client):
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}