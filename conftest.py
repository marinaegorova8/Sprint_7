import pytest
from helpers import (
    generate_courier_payload,
    register_new_courier_and_return_login_password,
    get_courier_id,
    delete_courier,
    create_new_order_and_return_track,
    get_order_id_by_track
)


@pytest.fixture
def courier_payload():
    """Генерирует данные для нового курьера и удаляет его после теста, если он был создан."""
    payload = generate_courier_payload()
    yield payload
    courier_id = get_courier_id(payload["login"], payload["password"])
    delete_courier(courier_id)


@pytest.fixture
def created_courier():
    """Создаёт курьера, возвращает его [login, password, firstName] и удаляет после теста."""
    courier_data = register_new_courier_and_return_login_password()
    yield courier_data
    if courier_data:
        courier_id = get_courier_id(courier_data[0], courier_data[1])
        delete_courier(courier_id)


@pytest.fixture
def created_courier_with_id():
    """Создаёт курьера, возвращает словарь с данными и id, а после теста удаляет курьера."""
    courier_data = register_new_courier_and_return_login_password()
    courier_id = get_courier_id(courier_data[0], courier_data[1])
    yield {
        "login": courier_data[0],
        "password": courier_data[1],
        "firstName": courier_data[2],
        "id": courier_id
    }
    delete_courier(courier_id)


@pytest.fixture
def created_order():
    """Создаёт новый заказ и возвращает его track и внутренний id."""
    track = create_new_order_and_return_track()
    order_id = get_order_id_by_track(track)
    return {"track": track, "id": order_id}