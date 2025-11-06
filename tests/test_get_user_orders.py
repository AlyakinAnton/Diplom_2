import pytest
import requests
import allure
from tests.conftest import *
from src.urls import Urls

class TestGetOrders:
    @allure.title("Получение списка заказов аутентифицированным пользователем")
    def test_get_orders_authenticated_user_success(self, session, random_user):
        headers = {'Authorization': random_user['accessToken']}
        with allure.step("Отправляем GET-запрос на получение списка заказов"):
            response = session.get(Urls.get_user_orders, headers=headers)
        assert response.status_code == 200
        assert response.json()["success"]
        assert len(response.json()["orders"]) > 0

    @allure.title("Проверка ошибки при получении списка заказов без авторизации")
    def test_get_orders_unauthenticated_user_success(self, session):
        with allure.step("Отправляем GET-запрос на получение списка заказов без авторизации"):
            response = session.get(Urls.get_user_orders)
        assert response.status_code == 401
        assert not response.json()["success"]
        assert response.json()["message"] == "You need to be authenticated to perform this action"