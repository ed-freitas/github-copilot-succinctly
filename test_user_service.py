import pytest
import requests

import user_service


class DummyResponse:
    def __init__(self, status_code=200, payload=None):
        self.status_code = status_code
        self._payload = payload or {}

    def json(self):
        return self._payload


def test_fetch_user_profile_success(monkeypatch):
    def fake_get(url, timeout):
        assert url == "https://api.example.com/users/42"
        assert timeout == 5
        return DummyResponse(200, {"id": 42, "name": "Alice"})

    monkeypatch.setattr(user_service.requests, "get", fake_get)

    result = user_service.fetch_user_profile(42)

    assert result == {"id": 42, "name": "Alice"}


def test_fetch_user_profile_not_found(monkeypatch):
    monkeypatch.setattr(user_service.requests, "get", lambda url, timeout: DummyResponse(404))

    with pytest.raises(user_service.UserServiceError, match="not found"):
        user_service.fetch_user_profile(7)


def test_fetch_user_profile_timeout(monkeypatch):
    def fake_get(url, timeout):
        raise requests.exceptions.Timeout("timed out")

    monkeypatch.setattr(user_service.requests, "get", fake_get)

    with pytest.raises(user_service.UserServiceError, match="timed out"):
        user_service.fetch_user_profile(3)


def test_fetch_user_profile_connection_error(monkeypatch):
    def fake_get(url, timeout):
        raise requests.exceptions.ConnectionError("connection failed")

    monkeypatch.setattr(user_service.requests, "get", fake_get)

    with pytest.raises(user_service.UserServiceError, match="Network connection failed"):
        user_service.fetch_user_profile(9)
