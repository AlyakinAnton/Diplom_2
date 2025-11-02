from tests.conftest import *


class TestGetOrders:
    def test_get_orders_authenticated_user_success(self, session, random_user):
        headers = {'Authorization': random_user['accessToken']}
        response = session.get(Urls.get_user_orders, headers=headers)
        assert response.status_code == 200
        body = response.json()
        assert 'orders' in body.keys()
        assert 'total' in body.keys()

    def test_get_orders_unauthenticated_user_success(self, session):
        response = session.get(Urls.get_user_orders)
        assert response.status_code == 401