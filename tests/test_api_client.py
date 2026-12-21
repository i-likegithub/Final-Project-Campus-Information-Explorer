import pytest
import requests

from api_client import fetch_users, APIError


class FakeResponse:
    def raise_for_status(self):
        pass

    def json(self):
        return [
            {
                "id": 1,
                "name": "Test User"
            }
        ]


def test_fetch_users_success(monkeypatch):
    def mock_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr("api_client.requests.get", mock_get)

    users = fetch_users()

    assert len(users) == 1
    assert users[0]["name"] == "Test User"


def test_fetch_users_connection_error(monkeypatch):
    def mock_get(*args, **kwargs):
        raise requests.exceptions.ConnectionError("Connection failed")

    monkeypatch.setattr("api_client.requests.get", mock_get)

    with pytest.raises(APIError):
        fetch_users()