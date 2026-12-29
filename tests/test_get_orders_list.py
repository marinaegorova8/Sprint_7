import allure
import requests
from urls import Urls


class TestGetOrdersList:

    @allure.title("Получение списка заказов")
    @allure.description("Проверка, что в тело ответа возвращается список заказов и статус 200.")
    def test_get_orders_list_returns_list(self):
        response = requests.get(Urls.ORDERS_URL)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)