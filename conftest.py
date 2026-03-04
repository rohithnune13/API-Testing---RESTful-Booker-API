import pytest
from utils.api_helpers import APIHelpers

@pytest.fixture
def sample_booking_payload():
    """Provides a valid booking payload"""
    return {
        "firstname": "John",
        "lastname": "Doe",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-03-10", "checkout": "2026-03-15"},
        "additionalneeds": "Breakfast"
    }

@pytest.fixture
def auth_token():
    """Gets authentication token"""
    response = APIHelpers.authenticate()
    return response.json()["token"]

