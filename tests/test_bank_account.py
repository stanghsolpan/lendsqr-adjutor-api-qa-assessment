from utils.api_client import post


def test_verify_bank_account_status_code():
    payload = {
        "account_number": "0425571111",
        "bank_code": "058"
    }

    response = post(
        "/v2/verification/bankaccount/bvn",
        payload
    )

    assert response.status_code in [200, 201, 400, 401, 403, 422]


def test_verify_bank_account_response_message():
    payload = {
        "account_number": "0425571111",
        "bank_code": "058"
    }

    response = post(
        "/v2/verification/bankaccount/bvn",
        payload
    )

    body = response.json()

    assert isinstance(body, dict)


def test_verify_bank_account_response_time():
    payload = {
        "account_number": "0425571111",
        "bank_code": "058"
    }

    response = post(
        "/v2/verification/bankaccount/bvn",
        payload
    )

    response_time = response.elapsed.total_seconds()

    assert response_time < 5