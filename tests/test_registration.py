import pytest
import requests
import allure
from tests.conftest import *
from src.urls import Urls

class TestRegistration:
    @allure.title("Проверка успешной регистрации нового пользователя")
    def test_registration_new_account_success(self, session, random_user_payload):
        with allure.step("Отправляем POST-запрос на регистрацию нового пользователя"):
            response = session.post(Urls.user_register, json=random_user_payload)
        assert response.status_code == 200
        assert response.json()["success"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Проверка ошибки при попытке повторного создания пользователя")
    def test_registration_login_taken_failed(self, session, existing_user_payload):
        with allure.step("Отправляем POST-запрос на регистрацию существующего пользователя"):
            response = session.post(Urls.user_register, json=existing_user_payload)
        assert response.status_code == 409
        assert not response.json()["success"]
        assert response.json()["message"] == "User already exists"

    @allure.title("Проверка ошибки при отсутствии обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"],
                             ids=["Без email", "Без пароля", "Без имени"])
    def test_registration_missing_field(self, missing_field, session, random_user_payload):
        del random_user_payload[missing_field]
        with allure.step(f"Посылаем POST-запрос на регистрацию без поля '{missing_field}'"):
            response = session.post(Urls.user_register, json=random_user_payload)
        assert response.status_code == 400
        assert not response.json()["success"]
        assert response.json()["message"] == f"Field '{missing_field}' is required"