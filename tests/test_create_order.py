import copy
import allure
import pytest
import requests
from urls import Urls
from data import OrderData


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета самоката")
    @allure.description("Проверка, что можно указать BLACK, GREY, оба цвета или оставить поле пустым. Возвращается код 201 и track.")
    @pytest.mark.parametrize("color", OrderData.COLOR_OPTIONS)
    def test_create_order_with_different_colors_success(self, color):
        payload = copy.deepcopy(OrderData.DEFAULT_ORDER_BODY)
        payload["color"] = color

        response = requests.post(Urls.ORDERS_URL, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)