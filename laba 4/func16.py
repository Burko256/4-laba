import requests

def f_requests():
    return f"Статус сайту: {requests.get('https://api.github.com').status_code}"
