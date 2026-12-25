import requests


def is_Online(url="https://www.google.com", timeout=5):
    try:
        return requests.get(url, timeout=timeout).ok
    except requests.RequestException:
        return False
