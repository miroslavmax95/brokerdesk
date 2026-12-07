import requests


def test_create_client(base_url):
    response = requests.post(f"{base_url}/api/clients",
                             json={"name": "Api User", "email": "api@example.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "Api User"


def test_high_lvr_is_rejected(base_url):
    response = requests.post(f"{base_url}/api/applications",
                             json={"client_id": 1, "loan_amount": 477500, "property_value": 500000})
    assert response.status_code == 400
