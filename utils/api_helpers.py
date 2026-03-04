import requests

BASE_URL = "https://restful-booker.herokuapp.com"

class APIHelpers:
    @staticmethod
    def create_booking(payload):
        """POST /booking"""
        url = f"{BASE_URL}/booking"
        response = requests.post(url, json=payload)
        return response
    
    @staticmethod
    def get_booking(booking_id):
        """GET /booking/{id}"""
        url = f"{BASE_URL}/booking/{booking_id}"
        response = requests.get(url)
        return response
    
    @staticmethod
    def update_booking(booking_id, payload, token):
        """PUT /booking/{id} with auth token"""
        url = f"{BASE_URL}/booking/{booking_id}"
        headers = {"Cookie": f"token={token}"}
        response = requests.put(url, json=payload, headers=headers)
        return response
    
    @staticmethod
    def delete_booking(booking_id, token):
        """DELETE /booking/{id}"""
        url = f"{BASE_URL}/booking/{booking_id}"
        headers = {"Cookie": f"token={token}"}
        response = requests.delete(url, headers=headers)
        return response
    
    @staticmethod
    def authenticate(username="admin", password="password123"):
        """POST /auth to get token"""
        url = f"{BASE_URL}/auth"
        payload = {"username": username, "password": password}
        response = requests.post(url, json=payload)
        return response


    




