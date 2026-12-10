import requests 
# import random
# import string
import allure
from create_user import generate_random_string
from data import Urls, CourierData
from faker import Faker

fake = Faker('ru-RU') # создали объект-генератор


class TestsCourier:
    @allure.title("Тест создания курьера")
    def test_creare_courier_return_201_true():
        payload = CourierData.random_data_new_courier_and_return_login_password_first_name(fake.username(), fake.first_name())
        response = requests.post(Urls.COURIER, data=payload, verify=False)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

class TestsOrdersCount:
    pass

class Orders:
    pass