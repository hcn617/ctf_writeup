"""i wanna be the admin

問題url: https://alpacahack.com/challenges/i-wanna-be-the-admin
"""
import typing

import requests

URL = "http://34.170.146.252:41101/"

Role = typing.Literal["admin", "guest"]


def post_register(
    username: str, password: str, nickname: str, role: Role = "guest"
) -> str:
    """ユーザーの新規登録をする"""
    register_url = URL + "register"
    payload = {
        "username": username,
        "password": password,
        "nickname": nickname,
        "role": role,
    }
    res = requests.post(register_url, data=payload, timeout=10)
    return res.text


# 以下の関数は不要だけど、挙動確認で使ったので一応残しておきます。

# def get_register() -> str:
#     """ユーザー新規登録ページのhtmlを取得する"""
#     register_url = URL + "register"
#     res = requests.get(register_url, timeout=10)
#     return res.text


# def get_login() -> str:
#     """ログインページのhtmlを取得する"""
#     login_url = URL + "login"
#     res = requests.get(login_url, timeout=10)
#     return res.text


# def post_login(username: str, password: str) -> str:
#     """ログインをする"""
#     login_url = URL + "login"
#     payload = {"username": username, "password": password}
#     res = requests.post(login_url, data=payload, timeout=10)
#     return res.text


# def logout() -> str:
#     """ログアウトをする"""
#     logout_url = URL + "logout"
#     res = requests.get(logout_url, timeout=10)
#     return res.text


if __name__ == "__main__":
    username = "haruka"
    password = "harukapass"
    nickname = "haru"

    res_html = post_register(username, password, nickname, role="admin")
    print(res_html)
