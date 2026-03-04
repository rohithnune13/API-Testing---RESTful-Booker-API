import pytest
from utils.api_helpers import APIHelpers

# ------------------ Create Booking ------------------

def test_create_booking_valid(sample_booking_payload):
    response = APIHelpers.create_booking(sample_booking_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["booking"]["firstname"] == "John"
    assert data["booking"]["totalprice"] == 150

def test_create_booking_missing_field(sample_booking_payload):
    payload = sample_booking_payload.copy()
    del payload["firstname"]
    response = APIHelpers.create_booking(payload)
    # API may return 500 for missing required fields
    assert response.status_code in [400, 500]

def test_create_multiple_bookings(sample_booking_payload):
    """Test creating multiple bookings consecutively"""
    booking_ids = []
    for i in range(3):
        payload = sample_booking_payload.copy()
        payload["firstname"] = f"User{i}"
        response = APIHelpers.create_booking(payload)
        assert response.status_code == 200
        booking_ids.append(response.json()["bookingid"])
    # Ensure all booking IDs are unique
    assert len(set(booking_ids)) == 3

# ------------------ Get Booking ------------------

def test_get_booking_valid(sample_booking_payload):
    create_resp = APIHelpers.create_booking(sample_booking_payload)
    booking_id = create_resp.json()["bookingid"]
    response = APIHelpers.get_booking(booking_id)
    assert response.status_code == 200
    assert response.json()["firstname"] == "John"

def test_get_booking_invalid_id():
    response = APIHelpers.get_booking(999999)
    assert response.status_code == 404

# ------------------ Update Booking ------------------

def test_update_booking_valid(sample_booking_payload, auth_token):
    create_resp = APIHelpers.create_booking(sample_booking_payload)
    booking_id = create_resp.json()["bookingid"]
    payload = sample_booking_payload.copy()
    payload["totalprice"] = 200
    response = APIHelpers.update_booking(booking_id, payload, auth_token)
    assert response.status_code == 200
    assert response.json()["totalprice"] == 200

def test_update_booking_invalid_token(sample_booking_payload):
    create_resp = APIHelpers.create_booking(sample_booking_payload)
    booking_id = create_resp.json()["bookingid"]
    payload = sample_booking_payload.copy()
    payload["totalprice"] = 250
    response = APIHelpers.update_booking(booking_id, payload, "wrongtoken")
    assert response.status_code in [403, 401]

def test_update_booking_missing_field(sample_booking_payload, auth_token):
    create_resp = APIHelpers.create_booking(sample_booking_payload)
    booking_id = create_resp.json()["bookingid"]
    payload = sample_booking_payload.copy()
    del payload["lastname"]
    response = APIHelpers.update_booking(booking_id, payload, auth_token)
    assert response.status_code in [400, 500]

# ------------------ Delete Booking ------------------

def test_delete_booking(sample_booking_payload, auth_token):
    create_resp = APIHelpers.create_booking(sample_booking_payload)
    booking_id = create_resp.json()["bookingid"]
    response = APIHelpers.delete_booking(booking_id, auth_token)
    assert response.status_code == 201

def test_delete_booking_invalid_token(sample_booking_payload):
    create_resp = APIHelpers.create_booking(sample_booking_payload)
    booking_id = create_resp.json()["bookingid"]
    response = APIHelpers.delete_booking(booking_id, "wrongtoken")
    assert response.status_code in [403, 401]

def test_delete_booking_invalid_id(auth_token):
    response = APIHelpers.delete_booking(999999, auth_token)
    assert response.status_code in [405, 404]  # Depending on API


