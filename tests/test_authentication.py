import pytest
import requests
import allure
from tests.conftest import *
from src.urls import Urls

class TestAuthentication:
    @allure.title("Проверка успешной аутентификации пользователя")
    def test_auth_existing_account_success(self, session, existing_user_payload):
        with allure.step(f"Посылаем POST-запрос на аутентификацию"):
            response = session.post(Urls.user_auth, json=existing_user_payload)
        assert response.status_code == 200
        assert response.json()["success"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Проверка ошибки при входе с неверными данными")
    @pytest.mark.parametrize("field_to_modify,value_modifier",
                            [("email", ".wrong"), ("password", "!wrong")],
                            ids=["Неверный логин", "Неверный пароль"])
    def test_auth_with_incorrect_data(self, field_to_modify, value_modifier, session, random_user_payload):
        modified_payload = dict(random_user_payload)
        modified_payload[field_to_modify] += value_modifier
        with allure.step(f"Посылаем POST-запрос на аутентификацию с неверными данными ({field_to_modify})"):
            response = session.post(Urls.user_auth, json=modified_payload)
        assert response.status_code == 401
        assert not response.json()["success"]
        assert response.json()["message"] == "email or password are incorrect"