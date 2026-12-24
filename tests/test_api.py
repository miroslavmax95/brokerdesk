from email.policy import strict

import requests
import pytest


def test_create_client(base_url):
    response = requests.post(f"{base_url}/api/clients",
                             json={"name": "Api User", "email": "api@example.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "Api User"


@pytest.mark.parametrize(
    "property_value, loan_amount, expected_code",
    [
        (500000, 400000, 201),
        (500000, 450000, 201),
        (500000, 470000, 201),
        (500000, 475000, 201),
        pytest.param(500000, 475001, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        pytest.param(500000, 475010, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        pytest.param(500000, 475100, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        pytest.param(500000, 476000, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        pytest.param(500000, 476101, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        pytest.param(500000, 479999, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        (500000, 480000, 400),
        (500000, 0, 400),
        (500000, 1, 201),
        (500000, -290000, 400),
        (800000, 760000, 201),
        pytest.param(800000, 760001, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        pytest.param(800000, 767999, 400, marks=pytest.mark.xfail(reason="bug in the application", strict=True)),
        (800000, 768000, 400)

    ],
)
def test_lvr_acceptance(base_url, property_value, loan_amount, expected_code):
    response = requests.post(
        f"{base_url}/api/applications",
        json={"client_id": 1, 'property_value': property_value, "loan_amount": loan_amount},
    )
    assert response.status_code == expected_code, response.text