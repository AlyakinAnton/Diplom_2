from tests.conftest import *


class TestRegistration:
    def test_registration_new_account_success(self, session, random_user_payload):
        response = session.post(Urls.user_register, json=random_user_payload)
        assert response.status_code == 200
        body = response.json()
        assert 'accessToken' in body.keys()
        assert 'refreshToken' in body.keys()

    @pytest.mark.parametrize('empty_field', UsersData.credentials_with_empty_field)
    def test_registration_one_required_field_is_empty_failed(self, session, empty_field):
        response = session.post(Urls.user_register, json=empty_field)
        assert response.status_code == 403

    def test_registration_login_taken_failed(self, session, existing_user_payload):
        new_payload = dict(existing_user_payload)
        new_payload['password'] = create_random_password()
        new_payload['name'] = create_random_username()
        response = session.post(Urls.user_register, json=new_payload)
        assert response.status_code == 403