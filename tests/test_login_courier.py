import allure
import pytest
import requests
from urls import Urls
from data import TestData, ResponseMessages


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    @allure.description("Проверка, что курьер может авторизоваться при передаче валидных логина и пароля. Возвращается код 200 и id.")
    def test_login_courier_success(self, created_courier):
        payload = {
            "login": created_courier[0],
            "password": created_courier[1]
        }
        response = requests.post(Urls.COURIER_LOGIN_URL, json=payload)

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Авторизация без одного из обязательных полей")
    @allure.description("Проверка, что при отсутствии login или password возвращается ошибка 400.")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field_returns_error(self, created_courier, missing_field):
        payload = {
            "login": created_courier[0],
            "password": created_courier[1]
        }
        del payload[missing_field]

        response = requests.post(Urls.COURIER_LOGIN_URL, json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.COURIER_LOGIN_NOT_ENOUGH_DATA

    @allure.title("Авторизация с неверным логином или паролем")
    @allure.description("Проверка, что при указании неправильного логина или пароля система возвращает ошибку 404.")
    @pytest.mark.parametrize("field,wrong_value", [
        ("login", TestData.NON_EXISTENT_LOGIN),
        ("password", TestData.WRONG_PASSWORD)
    ])
    def test_login_courier_wrong_credentials_returns_error(self, created_courier, field, wrong_value):
        payload = {
            "login": created_courier[0],
            "password": created_courier[1]
        }
        payload[field] = wrong_value

        response = requests.post(Urls.COURIER_LOGIN_URL, json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.COURIER_NOT_FOUND

    @allure.title("Авторизация под несуществующим пользователем")
    @allure.description("Проверка, что запрос с несуществующей парой логин-пароль возвращает ошибку 404.")
    def test_login_non_existent_courier_returns_error(self):
        payload = {
            "login": TestData.NON_EXISTENT_LOGIN,
            "password": TestData.WRONG_PASSWORD
        }
        response = requests.post(Urls.COURIER_LOGIN_URL, json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.COURIER_NOT_FOUND