import allure
import requests
from urls import Urls
from data import TestData, ResponseMessages


class TestDeleteCourier:

    @allure.title("Успешное удаление курьера")
    @allure.description("Проверка, что при передаче валидного id курьер удаляется, возвращается код 200 и {'ok': True}.")
    def test_delete_courier_success(self, created_courier_with_id):
        courier_id = created_courier_with_id["id"]
        response = requests.delete(f"{Urls.COURIER_DELETE_URL}{courier_id}")

        assert response.status_code == 200
        assert response.json() == ResponseMessages.OK_TRUE

    @allure.title("Удаление курьера без передачи id")
    @allure.description("Проверка, что запрос на удаление без id возвращает ошибку.")
    def test_delete_courier_without_id_returns_error(self):
        response = requests.delete(Urls.COURIER_DELETE_URL)

        assert response.status_code in (400, 404)
        assert "message" in response.json()

    @allure.title("Удаление курьера с несуществующим id")
    @allure.description("Проверка, что при передаче несуществующего id возвращается ошибка 404.")
    def test_delete_non_existent_courier_returns_error(self):
        response = requests.delete(f"{Urls.COURIER_DELETE_URL}{TestData.NON_EXISTENT_ID}")

        assert response.status_code == 404
        assert response.json()["message"] == ResponseMessages.COURIER_DELETE_NOT_FOUND