from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_health_check():

    response = client.get(
        "/api/v1/"
    )

    assert response.status_code == 200

    assert response.json() == {

        "status": "healthy",

        "service":
            "Government Grievance AI System"
    }


def test_predict():

    payload = {

        "complaint":
            "No water supply since morning please help urgently"
    }

    response = client.post(
        "/api/v1/predict",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert "department" in data

    assert "urgency" in data

    assert "sentiment" in data

    assert "priority_score" in data