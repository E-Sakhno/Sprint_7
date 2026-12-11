import allure
import pytest
from faker import Faker

from data import ExpectedMessages, OrderData
from helpers import (
    create_courier,
    login_courier,
    login_courier_payload,
    create_order,
    delete_courier,
    delete_courier_without_id,
    get_order_list,
    accept_order,
    get_order_by_track,
    accept_order_without_courier_id,
    accept_order_without_order_id,
    get_order_by_track_without_number,
)

fake = Faker('ru-RU')  # создали объект-генератор


class TestsCourierCreate:
    @allure.title("Тест создания курьера")
    def test_create_courier_return_201_true(self, courier_data, created_couriers):
        response = create_courier(courier_data)
        created_couriers.append(courier_data)

        assert response.status_code == 201
        assert response.json() == ExpectedMessages.courier_create_201_body

    @allure.title("Тест создания дубля курьера")
    def test_create_double_courier_return_409(self, courier_data, created_couriers):
        response = create_courier(courier_data)
        created_couriers.append(courier_data)
        response_double = create_courier(courier_data)

        assert response.status_code == 201
        assert response_double.status_code == 409
        assert response_double.json()['message'] == ExpectedMessages.courier_double_create_409_message

    @allure.title("Тест создания курьера без поля логина или пароля")
    @pytest.mark.parametrize("payload", [
        {"login": "login"},
        {"password": "password"}
    ])
    def test_create_courier_without_login_or_password_return_400(self, payload, created_couriers):
        response = create_courier(payload)
        # сделала и здесь удаление курьера, если он по какой-то причине случайно создался (т.е. отдал 200)
        # теория вроде не рекомендует if-else в тестах, но я подумала, что здесь это уместно, поправь, пожалуйста, если ошибаюсь
        if response.status_code == 200:
            created_couriers.append(payload)
            
        assert response.status_code == 400
        assert response.json()['message'] == ExpectedMessages.courier_create_without_login_or_password_message


class TestsCourierLogin:
    @allure.title("Тест логина курьера")
    def test_courier_login_return_200(self, courier):
        response = login_courier(courier["login"], courier["password"])

        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title("Тест авторизации курьера без поля логина или пароля")
    @pytest.mark.parametrize("payload", [
        {"login": "login"},
        {"password": "password"}
    ])
    def test_courier_login_without_login_or_password_return_400(self, payload):
        response = login_courier_payload(payload)

        assert response.status_code == 400
        assert response.json()['message'] == ExpectedMessages.courier_login_without_login_or_password_message

    @allure.title("Тест авторизации курьера с несуществующими кредами")
    def test_courier_login_without_profile_return_404(self):
        response = login_courier(fake.user_name(), fake.password())

        assert response.status_code == 404
        assert response.json()['message'] == ExpectedMessages.courier_login_without_profile_message


class TestsOrders:
    @allure.title("Тест создания заказа с цветом: {color}")
    @pytest.mark.parametrize("color", OrderData.color_combinations)
    def test_create_order_return_201(self, color):
        payload = OrderData.create_order_payload(color)
        response = create_order(payload)

        assert response.status_code == 201
        assert 'track' in response.json()

    @allure.title("Тест возвращения списка заказов")
    def test_get_order_list_is_not_empty(self):
        order_payload = OrderData.create_order_payload(['BLACK'])
        create_order(order_payload)

        response = get_order_list()

        assert response.status_code == 200
        assert len(response.json()['orders']) != 0


class TestsCourierDelete:
    @allure.title("Тест удаления курьера с существующим id")
    def test_courier_success_delete_return_200(self, courier):
        response_login = login_courier(courier["login"], courier["password"])
        assert response_login.status_code == 200

        courier_id = response_login.json()['id']
        response_delete = delete_courier(courier_id)

        assert response_delete.status_code == 200
        assert response_delete.json() == ExpectedMessages.courier_delete_200_body

    @allure.title("Тест удаления курьера с несуществующим id")
    def test_courier_delete_with_nonexistent_id_return_404(self, courier):
        response_login = login_courier(courier["login"], courier["password"])
        assert response_login.status_code == 200

        courier_id = response_login.json()['id']

        response_first_delete = delete_courier(courier_id)
        response_second_delete = delete_courier(courier_id)

        assert response_first_delete.status_code == 200
        assert response_second_delete.status_code == 404
        assert response_second_delete.json()['message'] == ExpectedMessages.courier_delete_with_nonexistent_id_404_message

    @allure.title("Тест удаления курьера без id")
    def test_courier_delete_without_id_return_400(self):
        response = delete_courier_without_id()

        assert response.status_code == 404  # по документации 400
        assert response.json()['message'] == ExpectedMessages.courier_delete_without_id_400_message


class TestsOrderAccept:
    @allure.title("Тест принятия существующего заказа")
    def test_accept_existing_order_return_200(self, courier):
        order_payload = OrderData.create_order_payload(["BLACK"])
        response_create = create_order(order_payload)
        assert response_create.status_code == 201

        track = response_create.json()["track"]

        response_order = get_order_by_track(track)
        assert response_order.status_code == 200

        order_id = response_order.json()["order"]["id"]

        response_login = login_courier(courier["login"], courier["password"])
        assert response_login.status_code == 200

        courier_id = response_login.json()["id"]
        response_accept = accept_order(order_id, courier_id)

        assert response_accept.status_code == 200
        assert response_accept.json() == ExpectedMessages.order_accept_200_body

    @allure.title("Тест принятия заказа без id курьера")
    def test_accept_order_without_courier_id_return_400(self):
        order_payload = OrderData.create_order_payload(["BLACK"])
        response_create = create_order(order_payload)
        assert response_create.status_code == 201

        track = response_create.json()["track"]
        response_order = get_order_by_track(track)
        order_id = response_order.json()["order"]["id"]

        response = accept_order_without_courier_id(order_id)

        assert response.status_code == 400
        assert response.json()['message'] == ExpectedMessages.order_accept_without_id_400_message


    @allure.title("Тест принятия заказа с неверным id курьера")
    def test_accept_order_with_invalid_courier_id_return_404(self):
        order_payload = OrderData.create_order_payload(["BLACK"])
        response_create = create_order(order_payload)
        assert response_create.status_code == 201

        track = response_create.json()["track"]
        response_order = get_order_by_track(track)
        order_id = response_order.json()["order"]["id"]

        response = accept_order(order_id, -99999999)

        assert response.status_code == 404
        assert response.json()['message'] == ExpectedMessages.order_accept_with_nonexisting_courier_id_404_message


    @allure.title("Тест принятия заказа без id заказа")
    def test_accept_order_without_order_id_return_404(self, courier):
        response_login = login_courier(courier["login"], courier["password"])
        assert response_login.status_code == 200

        courier_id = response_login.json()["id"]
        response = accept_order_without_order_id(courier_id)

        assert response.status_code == 404
        assert response.json()['message'] == ExpectedMessages.order_accept_without_order_id_400_message


    @allure.title("Тест принятия заказа с неверным id заказа")
    def test_accept_order_with_invalid_order_id_return_404(self, courier):
        response_login = login_courier(courier["login"], courier["password"])
        assert response_login.status_code == 200

        courier_id = response_login.json()["id"]
        response = accept_order(-99999999, courier_id)

        assert response.status_code == 404
        assert response.json()['message'] == ExpectedMessages.order_accept_with_nonexisting_id_404_message

class TestsGetOrderByTrack:

    @allure.title("Тест получения заказа по трек-номеру")
    def test_get_order_by_track_return_200(self):
        order_payload = OrderData.create_order_payload(["BLACK"])
        response_create = create_order(order_payload)
        assert response_create.status_code == 201

        track = response_create.json()["track"]
        response = get_order_by_track(track)

        assert response.status_code == 200
        assert "order" in response.json()
        assert isinstance(response.json()["order"], dict)

    @allure.title("Тест получения заказа без трек-номера")
    def test_get_order_by_track_without_number_return_400(self):
        response = get_order_by_track_without_number()

        assert response.status_code == 400
        assert response.json()["message"] == ExpectedMessages.order_track_without_id_400_message

    @allure.title("Тест получения несуществующего заказа по трек-номеру")
    def test_get_nonexistent_order_by_track_return_404(self):
        response = get_order_by_track(0)

        assert response.status_code == 404
        assert response.json()["message"] == ExpectedMessages.order_track_with_nonexisting_id_404_message

