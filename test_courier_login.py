import os

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


class TestCourierLogin:

    @pytest.mark.parametrize(
        "login_type, password_type, expected_status",
        [
            ("valid", "valid", 200),
            ("missing", "valid", 400),
            ("valid", "missing", 400),
            ("invalid", "valid", 404),
            ("valid", "invalid", 404),
        ],
    )
    def test_courier_login(
        self,
        courier,
        login_type,
        password_type,
        expected_status,
    ):
        if login_type == "valid":
            login = courier["login"]
        elif login_type == "invalid":
            login = "nx12345678"
        else:
            login = None

        if password_type == "valid":
            password = courier["password"]
        elif password_type == "invalid":
            password = "0000"
        else:
            password = None

        payload = {
            "login": login,
            "password": password,
        }
        if login_type == "missing":
            payload.pop("login")
        if password_type == "missing":
            payload.pop("password")

        response = requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload)

        assert response.status_code == expected_status

        body = response.json()
        if expected_status == 200:
            assert "id" in body
            assert body["id"] == courier["id"]
        elif expected_status == 400:
            assert body["message"] == "Недостаточно данных для входа"
        elif expected_status == 404:
            assert body["message"] == "Учетная запись не найдена"
            
