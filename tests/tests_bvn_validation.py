from utils.api_client import post


def test_initialize_bvn_consent_status_code():
    payload = {
        "contact": "08081234567"
    }

    response = post(
        "/v2/verification/bvn/12345678901",
        payload
    )

    assert response.status_code in [200, 201, 400, 422]


def test_initialize_bvn_consent_response_message():
    payload = {
        "contact": "08081234567"
    }

    response = post(
        "/v2/verification/bvn/12345678901",
        payload
    )

    body = response.json()

    assert "message" in body




def test_initialize_bvn_response_time():
    payload = {
        "contact": "08081234567"
    }

    response = post(
        "/v2/verification/bvn/12345678901",
        payload
    )

    response_time = response.elapsed.total_seconds()

    assert response_time < 5



    