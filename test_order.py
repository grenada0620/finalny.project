# Ваганова Любовь, 38-я когорта — Финальный проект. Инженер по тестированию плюс


import requests
import logging
import configuration
import data

logging.basicConfig(level=logging.INFO)

def create_order(body):
    logging.info(f"Создаем заказ с телом: {body}")
    response = requests.post(
        url=configuration.URL_SERVICE + configuration.ORDERS_URL,
        json=body,
        headers=data.headers,
        timeout=10
    )
    logging.info(f"Ответ сервера: {response.status_code}")
    response.raise_for_status()
    return response

def test_order_creation():
    # Создание заказа
    response = create_order(data.order_body)
    
    # Проверки
    assert response.status_code == 201, f"Ожидался статус 201, получен {response.status_code}"
    
    response_json = response.json()
    assert "track" in response_json, "В ответе отсутствует номер трека"
    
    track_number = response_json.get("track")
    assert track_number, "Номер трека не должен быть пустым"

if __name__ == "__main__":
    test_order_creation()