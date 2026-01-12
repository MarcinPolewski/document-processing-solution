import requests

BASE_URL = "http://api_gateway:8080"


def find_chunks(text_query, token, cookies, limit=10, offset=0):
    csrf_token = cookies.get("csrf_token")

    headers = {
        "Authorization": f"Bearer {token}",
        "X-CSRF-Token": csrf_token,
        "Content-Type": "application/json"
    }

    payload = {
        "text_query": text_query,
        "limit": limit,
        "offset": offset
    }

    response = requests.post(
        f"{BASE_URL}/files/find-chunks/",
        headers=headers,
        cookies=cookies,
        json=payload
    )

    response.raise_for_status()
    return response.json()
