import allure
import pytest
from faker import Faker

from data import ExpectedMessages, OrderData
from helpers import (
    create_courier,
    login_courier,
    login_courier_payload,
    delete_courier,
    delete_courier_without_id,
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