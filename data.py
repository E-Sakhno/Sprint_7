class Urls:
    BASE_URL = "https://qa-scooter.education-services.ru/api/v1"
    COURIER = f"{BASE_URL}/courier"
    COURIER_LOGIN = f"{BASE_URL}/courier/login"
    COURIER_BY_ID = f"{BASE_URL}/courier/{{courier_id}}"
    ORDERS = f"{BASE_URL}/orders"
    ORDERS_TRACK = f"{BASE_URL}/orders/track"
    ORDERS_ACCEPT = f"{BASE_URL}/orders/accept/{{id}}"
    ORDER_CANCEL = f"{BASE_URL}/orders/cancel"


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

    color_combinations = [
        [],
        ["BLACK",],
        ["GREY",],
        ["BLACK", "GREY"],
    ]


class ExpectedMessages:
    courier_create_201_body = {"ok": True}
    courier_double_create_409_message = ("Этот логин уже используется. Попробуйте другой.") # по документации нет фразы "Попробуйте другой."
    courier_create_without_login_or_password_message = ("Недостаточно данных для создания учетной записи")
    
    courier_login_without_login_or_password_message = "Недостаточно данных для входа"
    courier_login_without_profile_message = "Учетная запись не найдена"
    
    courier_delete_200_body = {"ok": True}
    courier_delete_with_nonexistent_id_404_message = "Курьера с таким id нет."
    courier_delete_without_id_400_message = "Not Found." # по документации "Недостаточно данных для удаления курьера"
    
    order_accept_200_body = {"ok": True}
    order_accept_without_id_400_message = "Недостаточно данных для поиска"
    order_accept_without_order_id_400_message = "Not Found." # по документации "Недостаточно данных для поиска"
    order_accept_with_nonexisting_id_404_message = "Заказа с таким id не существует"
    order_accept_with_nonexisting_courier_id_404_message = "Курьера с таким id не существует"

    order_track_without_id_400_message = "Недостаточно данных для поиска"
    order_track_with_nonexisting_id_404_message = "Заказ не найден"
