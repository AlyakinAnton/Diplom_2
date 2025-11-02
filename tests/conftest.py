import sys
import os

# Добавляем директорию src в путь поиска Python
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import requests
from src.data import *
from src.helpers import *
from src.urls import *

@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    yield s
    s.close()

@pytest.fixture
def random_user_payload():
    return {
        'email': create_random_email(),
        'password': create_random_password(),
        'name': create_random_username()
    }

@pytest.fixture
def existing_user_payload():
    return {
        'email': UsersData.email,
        'password': UsersData.password
    }

@pytest.fixture
def random_user(session, random_user_payload):
    resp = session.post(Urls.user_register, json=random_user_payload)
    yield resp.json()
    token = resp.json().get("accessToken")
    if token:
        session.delete(Urls.user_delete, headers={"Authorization": token})