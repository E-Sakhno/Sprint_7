from random import randint


class Urls:
    BASE_URL = "https://qa-scooter.education-services.ru/api/v1"
    COURIER = f"{BASE_URL}/courier"
    COURIER_LOGIN = f"{BASE_URL}/courier/login"
    COURIER_BY_ID = "/courier/{courier_id}"
    ORDERS = f"{BASE_URL}/orders"
    ORDER_CANCEL = f"{BASE_URL}/orders/cancel"

class CourierData:
    @staticmethod
    def random_data_new_courier_and_return_login_password_first_name(login, first_name):
        password = randint(1000000, 9999999)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        return payload


class OrderData:
    @staticmethod
    def create_order_payload(color: list[str]):
        payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
        }
        if color:
            payload["color"] = color
        return payload

    color_combitanion = [[], ['BLACK',], ["GREY",], ['BLACK', 'GREY']]


class ExpectedMessages:
    courier_create_201 = {"ok": True}
    courier_double_create_409 = "Этот логин уже используется. Попробуйте другой."
    courier_create_without_login_or_password = "Недостаточно данных для создания учетной записи"
    courier_login_without_login_or_password = "Недостаточно данных для входа"
    courier_login_without_profile =  "Учетная запись не найдена"
