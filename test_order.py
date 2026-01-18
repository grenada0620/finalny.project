# Ваганова Любовь, 38-я когорта — Финальный проект. Инженер по тестированию плюс

import requests
import logging
import configuration
import data

logging.basicConfig(level=logging.INFO)

def create_order(body):
    try:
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
    except requests.exceptions.RequestException as e:
        logging.error(f"Ошибка при создании заказа: {e}")
        return None

def test_order_creation():
    try:
        print("Начинаем тестирование создания заказа...")
        
        # Создание заказа
        response = create_order(data.order_body)
        
        if not response:
            print("Не удалось создать заказ")
            return
        
        # Проверка статуса
        if response.status_code == 201:
            print("Заказ успешно создан!")
            try:
                track_number = response.json().get("track")
                if track_number:
                    print(f"Номер трека: {track_number}")
                else:
                    print("В ответе отсутствует номер трека")
            except KeyError:
                print("Ошибка при обработке ответа")
        else:
            print(f"Ошибка создания заказа. Статус: {response.status_code}")
            print("Ответ сервера:", response.text)
            
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    test_order_creation()