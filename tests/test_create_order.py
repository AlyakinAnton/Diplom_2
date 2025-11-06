import pytest
import requests
import allure
from tests.conftest import *
from src.urls import Urls

class TestCreateOrder:
    @allure.title("Проверка успешного создания заказа аутентифицированным пользователем")
    def test_create_order_authenticated_user_success(self, session, random_user):
        headers = {'Authorization': random_user['accessToken']}
        with allure.step("Отправляем POST-запрос на создание заказа"):
            response = session.post(Urls.order_create, json={'ingredients': IngredientData.burger_1}, headers=headers)
        assert response.status_code == 200
        assert response.json()["success"]
        assert "number" in response.json()["order"].keys()

    @allure.title("Проверка создания заказа без авторизации")
    def test_create_order_unauthenticated_user_success(self, session):
        with allure.step("Отправляем POST-запрос на создание заказа без авторизации"):
            response = session.post(Urls.order_create, json={'ingredients': IngredientData.burger_1})
        assert response.status_code == 200
        assert response.json()["success"]

    @allure.title("Проверка попытки создания заказа с пустыми ингредиентами")
    def test_create_order_empty_ingredients_authenticated_user_expected_error(self, session, random_user):
        headers = {'Authorization': random_user['accessToken']}
        with allure.step("Отправляем POST-запрос на создание заказа с пустыми ингредиентами"):
            response = session.post(Urls.order_create, json={'ingredients': []}, headers=headers)
        assert response.status_code == 400
        assert not response.json()["success"]
        assert response.json()["message"] == "Ingredients list cannot be empty"