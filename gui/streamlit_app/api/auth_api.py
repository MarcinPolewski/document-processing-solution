import requests

BASE_URL = "http://api_gateway:8080"


def get_csrf_token(session: requests.Session) -> str:
    resp = session.get(f"{BASE_URL}/auth/csrf-token")
    resp.raise_for_status()
    return resp.json()["token"]


def register(username: str, email: str, password: str) -> dict:
    with requests.Session() as session:
        csrf_token = get_csrf_token(session)

        headers = {"X-CSRF-Token": csrf_token}

        response = session.post(
            f"{BASE_URL}/auth/register",
            json={"username": username, "email": email, "password": password},
            headers=headers
        )

        if response.status_code != 200:
            raise Exception(response.text)

        return response.json()
