import pytest
from utils.api_helpers import APIHelpers

def test_auth_valid_credentials():
    """Test login with valid credentials"""
    response = APIHelpers.authenticate()
    assert response.status_code == 200
    assert "token" in response.json()

def test_auth_invalid_username():
    """Test login with invalid username"""
    response = APIHelpers.authenticate(username="wronguser")
    assert response.status_code == 200
    # API returns 200 but no token
    assert "token" not in response.json()

def test_auth_invalid_password():
    """Test login with invalid password"""
    response = APIHelpers.authenticate(password="wrongpass")
    assert response.status_code == 200
    assert "token" not in response.json()

def test_auth_missing_fields():
    """Test login with missing fields"""
    import requests
    url = "https://restful-booker.herokuapp.com/auth"
    response = requests.post(url, json={})
    # API returns 200 but no token
    assert response.status_code == 200
    assert "token" not in response.json()

