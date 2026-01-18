import configuration
import requests
import data


def create_order(body):
    return requests.post (configuration.URL_SERVICE + configuration.ORDERS_URL,
                         json=body,
                         headers=data.headers)

# Получение заказа по номеру трекера
def get_order(track_number):
    get_order_url = f"{configuration.URL_SERVICE}/api/v1/orders/track?t={track_number}"
    response = requests.get(get_order_url)
    return response