import json
import requests
from urllib.parse import urljoin
from seetings import api_url_config
from common.decorators import log_api
from tools.glaoble_data import Globe_Data


class Api_Base():

    def __init__(self,header):
        self.headers = header


    @log_api
    def api_requests_send(self, data, url, method, is_token, token=None):
        new_url = self.handle_url(url)
        self.handle_token(is_token, token)
        if method == "post":
            if data:
                data = json.dumps(data)
            response = requests.request(method=method, headers=self.headers, data=data, url=new_url).json()
            return response
        elif method == "get":
            response = requests.request(method=method, headers=self.headers, params=data, url=new_url).json()
            return response
        return None


    def handle_url(self, url):
        """
        拼接接口公共路径 + 具体接口路径
        :param url: 具体接口路径，如 /api/insurance/auth/token/
        :return: 完整url，如 http://127.0.0.1:8001/api/insurance/auth/token/
        """
        return urljoin(api_url_config, url)

    def handle_token(self, is_token, token=None):
        """
        根据 is_token 处理请求头中的 token
        :param is_token: True 则添加 token，False 则移除 token
        :param token: token 值，若未传则使用 self.token
        """
        if is_token:
            auth_token = token if token else getattr(self, 'token', None)
            if auth_token:
                if str(auth_token).lower().startswith("bearer "):
                    self.headers["Authorization"] = auth_token
                else:
                    self.headers["Authorization"] = f"Bearer {auth_token}"
        else:
            self.headers.pop("Authorization", None)

    def get_token(self, data):
        """
        前置接口：获取 token 并存入全局变量
        :param data: 获取 token 的请求参数
        :return: Bearer token 字符串
        """
        response = self.api_requests_send(data, "/api/insurance/auth/token/", "post", is_token=False)
        if response and response.get("code") == 200:
            access_token = response["data"]["access_token"]
            bearer_token = f"Bearer {access_token}"
            self.token = bearer_token
            Globe_Data.token = bearer_token
            return bearer_token
        return None








