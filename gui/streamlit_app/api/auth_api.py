import requests

BASE_URL = "http://api_gateway:8080"


def get_csrf_token(session: requests.Session) -> str:
    resp = session.get(f"{BASE_URL}/auth/csrf-token")
    resp.raise_for_status()
    return resp.json()["token"]


def register(session: requests.Session, username: str, email: str, password: str) -> dict:
    csrf_token = get_csrf_token(session)
    headers = {"X-CSRF-Token": csrf_token}

    response = session.post(
        f"{BASE_URL}/auth/register",
        json={"username": username, "email": email, "password": password},
        headers=headers
    )

    response.raise_for_status()
    return response.json()


def login(session: requests.Session, email: str, password: str) -> dict:
    csrf_token = get_csrf_token(session)
    headers = {"X-CSRF-Token": csrf_token}

    response = session.post(
        f"{BASE_URL}/auth/login",
        json={"email": email, "password": password},
        headers=headers
    )

    response.raise_for_status()
    data = response.json()
    return {"token": data["token"], "cookies": session.cookies}
