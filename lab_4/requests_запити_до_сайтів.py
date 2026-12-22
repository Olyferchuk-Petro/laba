import requests


def run():
    request = requests.Request("GET", "https://example.com", params={"q": "Python"})
    return request.prepare().url
