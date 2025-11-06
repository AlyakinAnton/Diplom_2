import pytest
import requests
import allure
from tests.conftest import *
from src.urls import Urls

class TestUserUpdate:
    @allure.title("Проверка успешного обновления данных пользователя")
    def test_update_user_authenticated_success(self, session, random_user):
        update_data = {
            'email': create_random_email(),
            'password': create_random_password(),
            'name': create_random_username()
        }
        headers = {'Authorization': random_user['accessToken']}
        with allure.step("Отправляем PATCH-запрос на обновление данных пользователя"):
            response = session.patch(Urls.user_update, json=update_data, headers=headers)
        assert response.status_code == 200
        assert response.json()["success"]
        assert response.json()["user"]["email"] == update_data["email"]
        assert response.json()["user"]["name"] == update_data["name"]

    @allure.title("Проверка ошибки при попытке обновления данных без авторизации")
    def test_update_user_unauthenticated_expected_error(self, session):
        update_data = {
            'email': create_random_email(),
            'password': create_random_password(),
            'name': create_random_username()
        }
        with allure.step("Отправляем PATCH-запрос на обновление данных без авторизации"):
            response = session.patch(Urls.user_update, json=update_data)
        assert response.status_code == 401
        assert not response.json()["success"]
        assert response.json()["message"] == "You need to be authenticated to perform this action"