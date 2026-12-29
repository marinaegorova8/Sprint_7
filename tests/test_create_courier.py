import allure
import pytest
import requests
from urls import Urls
from data import ResponseMessages
from helpers import generate_courier_payload


class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    @allure.description("Проверка, что курьера можно создать, передав все обязательные поля. Возвращается код 201 и {'ok': True}.")
    def test_create_courier_success(self, courier_payload):
        response = requests.post(Urls.COURIER_URL, json=courier_payload)

        assert response.status_code == 201
        assert response.json() == ResponseMessages.OK_TRUE

    @allure.title("Запрос с повторяющимся данными")
    @allure.description("Проверка, что при повторном запросе с теми же данными возвращается ошибка 409.")
    def test_create_duplicate_courier_returns_error(self, courier_payload):
        requests.post(Urls.COURIER_URL, json=courier_payload)
        response = requests.post(Urls.COURIER_URL, json=courier_payload)

        assert response.status_code == 409
        assert ResponseMessages.COURIER_LOGIN_EXISTS in response.json()["message"]

    @allure.title("Создание курьера с уже существующим логином")
    @allure.description("Проверка, что если создать пользователя с логином, который уже есть, возвращается ошибка 409.")
    def test_create_courier_with_existing_login_returns_error(self, created_courier):
        new_payload = generate_courier_payload()
        new_payload["login"] = created_courier[0]

        response = requests.post(Urls.COURIER_URL, json=new_payload)

        assert response.status_code == 409
        assert ResponseMessages.COURIER_LOGIN_EXISTS in response.json()["message"]

    @allure.title("Создание курьера без одного из обязательных полей")
    @allure.description("Проверка, что если не передать login или password, запрос возвращает ошибку 400.")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_returns_error(self, missing_field):
        payload = generate_courier_payload()
        del payload[missing_field]

        response = requests.post(Urls.COURIER_URL, json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.COURIER_CREATE_NOT_ENOUGH_DATA