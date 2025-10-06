import requests
from configs.settings import ApiConfig

class BaseApiClient:
    def __init__(self):
        self.base_url = f"http://{ApiConfig.HOST}:{ApiConfig.PORT}{ApiConfig.BASE_PATH}"

    def _send(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return requests.request(method, url, **kwargs)

    def post(self, endpoint: str, json: dict) -> requests.Response:
        return self._send("POST", endpoint, json=json)

    def get(self, endpoint: str) -> requests.Response:
        return self._send("GET", endpoint)

    def put(self, endpoint: str, json: dict) -> requests.Response:
        return self._send("PUT", endpoint, json=json)

    def delete(self, endpoint: str) -> requests.Response:
        return self._send("DELETE", endpoint)