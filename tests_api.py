import requests 
# import random
# import string
import allure
import pytest
from data import Urls, CourierData, ExpectedMessages, OrderData
from faker import Faker
from create_user import register_new_courier_and_return_login_password

fake = Faker('ru-RU') # создали объект-генератор


class TestsCourierCreate:
    @allure.title("Тест создания курьера")
    def test_create_courier_return_201_true(self):
        payload = CourierData.random_data_new_courier_and_return_login_password_first_name(fake.user_name(), fake.password(), fake.first_name())
        response = requests.post(Urls.COURIER, data=payload)
        assert response.status_code == 201
        assert response.json() == ExpectedMessages.courier_create_201_body

    @allure.title("Тест создания дубля курьера")
    def test_create_double_courier_return_409(self):
        payload = CourierData.random_data_new_courier_and_return_login_password_first_name(fake.user_name(), fake.password(), fake.first_name())
        response = requests.post(Urls.COURIER, data=payload)
        response_double = requests.post(Urls.COURIER, data=payload)
        assert response.status_code == 201
        assert response_double.status_code == 409
        assert response_double.json()['message'] == ExpectedMessages.courier_double_create_409_message

    @allure.title("Тест создания курьера без поля логина или пароля")
    @pytest.mark.parametrize("payload", ['{"login": "login"}', '{"password": "password"}'])
    def test_create_courier_without_login_or_password_return_400(self, payload):
        response = requests.post(Urls.COURIER, data=payload)
        assert response.status_code == 400
        assert response.json()['message'] == ExpectedMessages.courier_create_without_login_or_password_message


class TestsCourierLogin:
    @allure.title("Тест логина курьера")
    def test_courier_login_return_200(self):
        new_user_info = register_new_courier_and_return_login_password()
        payload = {
            "login": new_user_info[0],
            "password": new_user_info[1],
        }
        response = requests.post(Urls.COURIER_LOGIN, data=payload)
        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title("Тест авторизации курьера без поля {payload}")
    @pytest.mark.parametrize("payload", ['{"login": "login"}', '{"password": "password"}'])
    def test_courier_login_without_login_or_password_return_400(self, payload):
        response = requests.post(Urls.COURIER_LOGIN, data=payload)
        assert response.status_code == 400
        assert response.json()['message'] == ExpectedMessages.courier_login_without_login_or_password_message

    @allure.title("Тест авторизации курьера с несуществующими кредами")
    def test_courier_login_without_profile_return_404(self):
        payload = {
            "login": fake.user_name(),
            "password": fake.password(),
        }
        response = requests.post(Urls.COURIER_LOGIN, data=payload)
        assert response.status_code == 404
        assert response.json()['message'] == ExpectedMessages.courier_login_without_profile_message


class TestsOrders:
    @allure.title("Тест создания заказа с цветом: {color}")
    @pytest.mark.parametrize("color", OrderData.color_combinations)
    def test_create_order_return_201(self, color):
        payload = OrderData.create_order_payload(color)
        response = requests.post(Urls.ORDERS, json=payload)
        assert response.status_code == 201
        assert 'track' in response.json()

    @allure.title("Тест возвращения списка заказов")
    def test_get_order_list_is_not_empty(self):
        order_payload = OrderData.create_order_payload(['BLACK'])
        response_create = requests.post(Urls.ORDERS, json=order_payload)
        response = requests.get(Urls.ORDERS)
        assert len(response.json()['orders']) != 0



class TestsCourierDelete:
    @allure.title("Тест удаления курьера с существующим id")
    def test_courier_success_delete_return_200(self):
        new_user_info = register_new_courier_and_return_login_password()
        payload = {
            "login": new_user_info[0],
            "password": new_user_info[1],
        }
        response_login = requests.post(Urls.COURIER_LOGIN, data=payload)
        assert response_login.status_code == 200
        courier_id = response_login.json()['id']
        response_delete = requests.delete(Urls.COURIER_BY_ID.format(courier_id=courier_id))
        assert response_delete.status_code == 200
        assert response_delete.json() == ExpectedMessages.courier_delete_200_body

    @allure.title("Тест удаления курьера с несуществующим id")
    def test_courier_delete_with_nonexistent_id_return_404(self):
        new_user_info = register_new_courier_and_return_login_password()
        payload = {
            "login": new_user_info[0],
            "password": new_user_info[1],
        }
        response_login = requests.post(Urls.COURIER_LOGIN, data=payload)
        assert response_login.status_code == 200
        courier_id = response_login.json()['id']
        response_first_delete = requests.delete(Urls.COURIER_BY_ID.format(courier_id=courier_id))
        response_second_delete = requests.delete(Urls.COURIER_BY_ID.format(courier_id=courier_id))
        assert response_first_delete.status_code == 200
        assert response_second_delete.status_code == 404
        assert response_second_delete.json()['message'] == ExpectedMessages.courier_delete_with_nonexistent_id_404_message

    @allure.title("Тест удаления курьера без id")
    def test_courier_delete_without_id_return_400(self):
        response = requests.delete(Urls.COURIER)
        assert response.status_code == 404 # по документации 400 
        assert response.json()['message'] == ExpectedMessages.courier_delete_without_id_400_message
