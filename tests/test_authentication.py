from tests.conftest import *


class TestAuthentication:
    def test_auth_existing_account_success(self, session, existing_user_payload):
        response = session.post(Urls.user_auth, json=existing_user_payload)
        assert response.status_code == 200
        body = response.json()
        assert 'accessToken' in body.keys()
        assert 'refreshToken' in body.keys()

    def test_auth_with_wrong_login(self, session, random_user_payload):
        wrong_payload = dict(random_user_payload)
        wrong_payload['email'] += '.wrong'
        response = session.post(Urls.user_auth, json=wrong_payload)
        assert response.status_code == 401

    def test_auth_with_wrong_password(self, session, random_user_payload):
        wrong_payload = dict(random_user_payload)
        wrong_payload['password'] += '!wrong'
        response = session.post(Urls.user_auth, json=wrong_payload)
        assert response.status_code == 401