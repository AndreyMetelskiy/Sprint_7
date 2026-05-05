import requests
import random
import string
from data.constants import CONSTANTS

class ScooterAPI:
    
    @staticmethod
    def generate_courier_payload():
        def generate_random_string(length):
            letters = string.ascii_lowercase
            return ''.join(random.choice(letters) for _ in range(length))

        return {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

    @staticmethod
    def create_courier(payload):
        return requests.post(f"{CONSTANTS.BASE_URL}{CONSTANTS.CREATE_COURIER}", json=payload)

    @staticmethod
    def login_courier(login_data):
        return requests.post(f"{CONSTANTS.BASE_URL}{CONSTANTS.LOGIN_COURIER}", json=login_data)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f"{CONSTANTS.BASE_URL}{CONSTANTS.CREATE_COURIER}/{courier_id}")

    @staticmethod
    def register_new_order(colors=None):
        payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2024-06-06",
            "comment": "Saske, come back to Konoha",
            "color": colors or []
        }
        return requests.post(f"{CONSTANTS.BASE_URL}{CONSTANTS.CREATE_ORDER}", json=payload)

    @staticmethod
    def get_list_of_orders():
        return requests.get(f"{CONSTANTS.BASE_URL}{CONSTANTS.CREATE_ORDER}")
    
    @staticmethod
    def get_list_of_orders():
        url = f"{CONSTANTS.BASE_URL}{CONSTANTS.CREATE_ORDER}"
        return requests.get(url)

    @staticmethod
    def get_orders_list_from_response():
        response = ScooterAPI.get_list_of_orders()
        return response.json().get("orders", [])