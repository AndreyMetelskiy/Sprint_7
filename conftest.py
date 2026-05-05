

import pytest
from data.api_requests import ScooterAPI


@pytest.fixture
def delete_courier_after():
    couriers_to_clean = []
    yield couriers_to_clean
    for payload in couriers_to_clean:
        login_res = ScooterAPI.login_courier(payload)
        if login_res.status_code == 200:
            courier_id = login_res.json().get("id")
            ScooterAPI.delete_courier(courier_id)
            

@pytest.fixture
def courier_data():
    payload = ScooterAPI.generate_courier_payload()
    ScooterAPI.create_courier(payload)
    yield payload
    login_response = ScooterAPI.login_courier(payload)
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        ScooterAPI.delete_courier(courier_id)