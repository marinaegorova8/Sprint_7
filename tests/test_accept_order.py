import allure
import requests
from urls import Urls
from data import TestData, ResponseMessages


class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером")
    @allure.description("Проверка, что при передаче валидных id заказа и courierId возвращается код 200 и {'ok': True}.")
    def test_accept_order_success(self, created_courier_with_id, created_order):
        courier_id = created_courier_with_id["id"]
        order_id = created_order["id"]

        response = requests.put(
            f"{Urls.ORDER_ACCEPT_URL}{order_id}",
            params={"courierId": courier_id}
        )

        assert response.status_code == 200
        assert response.json() == ResponseMessages.OK_TRUE

    @allure.title("Принятие заказа без передачи id курьера")
    @allure.description("Проверка, что если не передать courierId, возвращается ошибка 400.")
    def test_accept_order_without_courier_id_returns_error(self, created_order):
        order_id = created_order["id"]

        response = requests.put(f"{Urls.ORDER_ACCEPT_URL}{order_id}")

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.ORDER_ACCEPT_NO_DATA

    @allure.title("Принятие заказа с неверным id курьера")
    @allure.description("Проверка, что при передаче несуществующего courierId возвращается ошибка 404.")
    def test_accept_order_with_wrong_courier_id_returns_error(self, created_order):
        order_id = created_order["id"]

        response = requests.put(
            f"{Urls.ORDER_ACCEPT_URL}{order_id}",
            params={"courierId": TestData.NON_EXISTENT_ID}
        )

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.ORDER_ACCEPT_WRONG_COURIER

    @allure.title("Принятие заказа с неверным id заказа")
    @allure.description("Проверка, что при передаче несуществующего id заказа возвращается ошибка 404.")
    def test_accept_order_with_wrong_order_id_returns_error(self, created_courier_with_id):
        courier_id = created_courier_with_id["id"]

        response = requests.put(
            f"{Urls.ORDER_ACCEPT_URL}{TestData.NON_EXISTENT_ID}",
            params={"courierId": courier_id}
        )

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.ORDER_ACCEPT_WRONG_ORDER

    @allure.title("Принятие заказа без передачи id заказа")
    @allure.description("Проверка, что запрос на принятие заказа без id заказа возвращает ошибку.")
    def test_accept_order_without_order_id_returns_error(self, created_courier_with_id):
        courier_id = created_courier_with_id["id"]

        response = requests.put(
            Urls.ORDER_ACCEPT_URL,
            params={"courierId": courier_id}
        )

        assert response.status_code in (400, 404)
        assert "message" in response.json()