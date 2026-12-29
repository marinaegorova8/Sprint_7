import allure
import requests
from urls import Urls
from data import TestData, ResponseMessages


class TestGetOrderByTrack:

    @allure.title("Успешное получение заказа по его номеру")
    @allure.description("Проверка, что при передаче валидного track возвращается код 200 и объект с заказом.")
    def test_get_order_by_track_success(self, created_order):
        track = created_order["track"]

        response = requests.get(Urls.ORDER_TRACK_URL, params={"t": track})

        assert response.status_code == 200
        assert "order" in response.json()
        assert response.json()["order"]["track"] == track

    @allure.title("Получение заказа без передачи номера")
    @allure.description("Проверка, что запрос без параметра t возвращает ошибку 400.")
    def test_get_order_without_track_returns_error(self):
        response = requests.get(Urls.ORDER_TRACK_URL)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.ORDER_GET_NO_TRACK

    @allure.title("Получение заказа с несуществующим номером")
    @allure.description("Проверка, что запрос с несуществующим track возвращает ошибку 404.")
    def test_get_order_with_non_existent_track_returns_error(self):
        response = requests.get(Urls.ORDER_TRACK_URL, params={"t": TestData.NON_EXISTENT_ID})

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.ORDER_NOT_FOUND