import requests 
# import random
# import string
import allure
import pytest
from data import Urls, CourierData, ExpectedMessages
from faker import Faker

fake = Faker('ru-RU') # создали объект-генератор


class TestsCourierCreate:
    @allure.title("Тест создания курьера")
    def test_create_courier_return_201_true(self):
        payload = CourierData.random_data_new_courier_and_return_login_password_first_name(fake.user_name(), fake.first_name())
        response = requests.post(Urls.COURIER, data=payload)
        assert response.status_code == 201
        assert response.json() == ExpectedMessages.courier_create_201

    @allure.title("Тест создания дубля курьера")
    def test_create_double_courier_return_409(self):
        payload = CourierData.random_data_new_courier_and_return_login_password_first_name(fake.user_name(), fake.first_name())
        response = requests.post(Urls.COURIER, data=payload)
        response_double = requests.post(Urls.COURIER, data=payload)
        assert response_double.status_code == 409
        assert response_double.json() == ExpectedMessages.courier_double_create_409

    @allure.title("Тест создания курьера без поля логина или пароля")
    @pytest.mark.parametrize("payload", ["{login: login}", "{password: password}"])
    def test_create_courier_without_login_or_password_return_400(self, payload):
        response = requests.post(Urls.COURIER, data=payload)
        assert response.status_code == 400
        assert response.json()['message'] == ExpectedMessages.courier_create_without_login_or_password  

class TestsOrdersCount:
    pass

class Orders:
    pass