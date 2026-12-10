import requests
import allure

from data import Urls


@allure.step("Создание курьера")
def create_courier(payload):
    response = requests.post(Urls.COURIER, data=payload)
    return response


@allure.step("Регистрация курьера и возврат логина и пароля")
def create_new_courier_and_return_login_password_first_name(
    login, password, first_name
):
    payload = {"login": login, "password": password, "firstName": first_name}
    return payload


@allure.step("Авторизация курьера")
def login_courier(login, password):
    payload = {"login": login, "password": password}
    response = requests.post(Urls.COURIER_LOGIN, data=payload)
    return response


@allure.step("Авторизация курьера с неполным payload")
def login_courier_payload(payload):
    response = requests.post(Urls.COURIER_LOGIN, data=payload)
    return response


@allure.step("Создание заказа")
def create_order(payload):
    response = requests.post(Urls.ORDERS, json=payload)
    return response


@allure.step("Удаление курьера по id")
def delete_courier(courier_id):
    url = Urls.COURIER_BY_ID.format(courier_id=courier_id)
    response = requests.delete(url)
    return response


@allure.step("Получение списка заказов")
def get_order_list():
    response = requests.get(Urls.ORDERS)
    return response


@allure.step("Принятие заказа курьером")
def accept_order(order_id, courier_id):
    url = Urls.ORDERS_ACCEPT.format(id=order_id)
    response = requests.put(url, params={"courierId": courier_id})
    return response


@allure.step("Удаление курьера без id")
def delete_courier_without_id():
    response = requests.delete(Urls.COURIER)
    return response


@allure.step("Получение заказа по трек-номеру")
def get_order_by_track(track):
    response = requests.get(Urls.ORDERS_TRACK, params={"t": track})
    return response

@allure.step("Принятие заказа без id курьера")
def accept_order_without_courier_id(order_id):
    url = Urls.ORDERS_ACCEPT.format(id=order_id)
    response = requests.put(url)
    return response


@allure.step("Принятие заказа без id заказа")
def accept_order_without_order_id(courier_id):
    url = f"{Urls.BASE_URL}/orders/accept"
    response = requests.put(url, params={"courierId": courier_id})
    return response


@allure.step("Получение заказа без трек-номера")
def get_order_by_track_without_number():
    response = requests.get(Urls.ORDERS_TRACK)
    return response