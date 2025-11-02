from tests.conftest import *


class TestUserUpdate:
    def test_update_user_authenticated_success(self, session, random_user):
        update_data = {
            'email': create_random_email(),
            'password': create_random_password(),
            'name': create_random_username()
        }
        headers = {'Authorization': random_user['accessToken']}
        response = session.patch(Urls.user_update, json=update_data, headers=headers)
        assert response.status_code == 200
        body = response.json()
        assert body['user']['email'] == update_data['email']
        assert body['user']['name'] == update_data['name']

    def test_update_user_unauthenticated_expected_error(self, session):
        update_data = {
            'email': create_random_email(),
            'password': create_random_password(),
            'name': create_random_username()
        }
        response = session.patch(Urls.user_update, json=update_data)
        assert response.status_code == 401