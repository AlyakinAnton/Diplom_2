from tests.conftest import *


class TestCreateOrder:
    def test_create_order_authenticated_user_success(self, session, random_user):
        ingredients = IngredientData.burger_1
        headers = {'Authorization': random_user['accessToken']}
        response = session.post(Urls.order_create, json={'ingredients': ingredients}, headers=headers)
        assert response.status_code == 200
        body = response.json()
        assert 'number' in body['order'].keys()

    def test_create_order_unauthenticated_user_success(self, session):
        ingredients = IngredientData.burger_1
        response = session.post(Urls.order_create, json={'ingredients': ingredients})
        assert response.status_code == 200

    def test_create_order_empty_ingredients_authenticated_user_expected_error(self, session, random_user):
        headers = {'Authorization': random_user['accessToken']}
        response = session.post(Urls.order_create, json={'ingredients': []}, headers=headers)
        assert response.status_code == 400

    def test_create_order_empty_ingredients_unauthenticated_user_expected_error(self, session):
        response = session.post(Urls.order_create, json={'ingredients': []})
        assert response.status_code == 400

    def test_create_order_invalid_ingredients_authenticated_user_expected_error(self, session, random_user):
        headers = {'Authorization': random_user['accessToken']}
        response = session.post(Urls.order_create, json={'ingredients': [IngredientData.invalid_hash_ingredient]},
                                headers=headers)
        assert response.status_code == 500