import random
import string
import requests
from urls import Urls
from data import OrderData


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }


def register_new_courier_and_return_login_password():
    login_pass = []
    payload = generate_courier_payload()

    response = requests.post(Urls.COURIER_URL, json=payload)

    if response.status_code == 201:
        login_pass.append(payload["login"])
        login_pass.append(payload["password"])
        login_pass.append(payload["firstName"])

    return login_pass


def get_courier_id(login, password):
    response = requests.post(
        Urls.COURIER_LOGIN_URL,
        json={"login": login, "password": password}
    )
    if response.status_code == 200:
        return response.json().get("id")
    return None


def delete_courier(courier_id):
    if courier_id:
        return requests.delete(f"{Urls.COURIER_DELETE_URL}{courier_id}")
    return None


def create_new_order_and_return_track():
    response = requests.post(Urls.ORDERS_URL, json=OrderData.DEFAULT_ORDER_BODY)
    if response.status_code == 201:
        return response.json().get("track")
    return None


def get_order_id_by_track(track):
    response = requests.get(Urls.ORDER_TRACK_URL, params={"t": track})
    if response.status_code == 200:
        return response.json().get("order", {}).get("id")
    return None