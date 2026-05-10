import requests
import pytest
import time

BASE_URL = "https://httpbin.org"

class TestStatusCode:
    """ステータスコードのテスト"""

    def test_get_success(self):
        """GETリクエストが正常に返ること"""
        res = requests.get(f"{BASE_URL}/get")
        assert res.status_code == 200

    def test_not_found(self):
        """存在しないURLが404を返ること"""
        res = requests.get(f"{BASE_URL}/status/404")
        assert res.status_code == 404

    def test_server_error(self):
        """サーバーエラーが500を返ること"""
        res = requests.get(f"{BASE_URL}/status/500")
        assert res.status_code == 500


class TestResponseTime:
    """レスポンスタイムのテスト"""

    def test_response_within_2_seconds(self):
        """レスポンスが2秒以内であること"""
        start = time.time()
        res = requests.get(f"{BASE_URL}/get")
        elapsed = time.time() - start

        assert res.status_code == 200
        assert elapsed < 2.0, f"レスポンスタイム超過: {elapsed:.2f}秒"


class TestResponseBody:
    """レスポンス内容のテスト"""

    def test_response_is_json(self):
        """レスポンスがJSON形式であること"""
        res = requests.get(f"{BASE_URL}/get")
        assert res.headers["Content-Type"] == "application/json"

    def test_response_has_url_field(self):
        """レスポンスにurlフィールドが含まれること"""
        res = requests.get(f"{BASE_URL}/get")
        body = res.json()
        assert "url" in body