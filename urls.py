class Urls:
    BASE_URL = "https://qa-scooter.education-services.ru"

    COURIER_URL = f"{BASE_URL}/api/v1/courier"
    COURIER_LOGIN_URL = f"{BASE_URL}/api/v1/courier/login"
    COURIER_DELETE_URL = f"{BASE_URL}/api/v1/courier/"

    ORDERS_URL = f"{BASE_URL}/api/v1/orders"
    ORDER_ACCEPT_URL = f"{BASE_URL}/api/v1/orders/accept/"
    ORDER_TRACK_URL = f"{BASE_URL}/api/v1/orders/track"