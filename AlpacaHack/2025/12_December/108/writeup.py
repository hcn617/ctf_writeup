"""108

問題url: https://alpacahack.com/challenges/108

Note:
    app.py 18行目
    resp.set_cookie("flag", FLAG)
    とあるので、cookieを見に行けばいい。
"""

import requests

URL = "http://34.170.146.252:21854/"


def get_index():
    """指定されたurlにアクセスする"""
    res = requests.get(URL, timeout=10)

    # 今回はcookie情報を返す
    return res.cookies


if __name__ == "__main__":
    print(get_index())
