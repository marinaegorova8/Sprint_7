class OrderData:
    DEFAULT_ORDER_BODY = {
        "firstName": "Игорь",
        "lastName": "Степанов",
        "address": "Москва, ул. Тверская, д. 50",
        "metroStation": 4,
        "phone": "+7 999 452 00 85",
        "rentTime": 5,
        "deliveryDate": "2026-12-30",
        "comment": "Позвонить за час до доставки",
        "color": ["BLACK"]
    }

    COLOR_OPTIONS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ]


class TestData:
    NON_EXISTENT_ID = 473829405
    NON_EXISTENT_LOGIN = "milk_908"
    WRONG_PASSWORD = "milk_password_3"


class ResponseMessages:
    OK_TRUE = {"ok": True}

    COURIER_LOGIN_EXISTS = "Этот логин уже используется"
    COURIER_CREATE_NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
    COURIER_LOGIN_NOT_ENOUGH_DATA = "Недостаточно данных для входа"
    COURIER_NOT_FOUND = "Учетная запись не найдена"
    COURIER_DELETE_NO_ID = "Недостаточно данных для удаления курьера"
    COURIER_DELETE_NOT_FOUND = "Курьера с таким id нет."

    ORDER_GET_NO_TRACK = "Недостаточно данных для поиска"
    ORDER_NOT_FOUND = "Заказ не найден"
    ORDER_ACCEPT_NO_DATA = "Недостаточно данных для поиска"
    ORDER_ACCEPT_WRONG_COURIER = "Курьера с таким id не существует"
    ORDER_ACCEPT_WRONG_ORDER = "Заказа с таким id не существует"