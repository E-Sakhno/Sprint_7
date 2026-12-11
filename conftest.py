
import pytest
from faker import Faker

from helpers import (
    create_new_courier_and_return_login_password_first_name,
    create_courier,
    login_courier,
    delete_courier
)

fake = Faker('ru-RU')


@pytest.fixture
def courier_data():
    payload = create_new_courier_and_return_login_password_first_name(
        fake.user_name(),
        fake.password(),
        fake.first_name()
    )
    return payload


@pytest.fixture
def courier(courier_data):
    response = create_courier(courier_data)
    assert response.status_code == 201

    yield courier_data

    response = login_courier(courier_data["login"], courier_data["password"])
    if response.status_code == 200:
        courier_id = response.json()["id"]
        delete_courier(courier_id)

@pytest.fixture
def created_couriers(courier_data):
    couriers = []

    yield couriers

    response = login_courier(courier_data["login"], courier_data["password"])

    if response.status_code == 200:
        courier_id = response.json()["id"]
        delete_courier(courier_id) 
