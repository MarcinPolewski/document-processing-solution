import requests

BASE_URL = "http://api_gateway:8080"


def upload_file(file, token, cookies):
    csrf_token = cookies.get("csrf_token")

    headers = {
        "Authorization": f"Bearer {token}",
        "X-CSRF-Token": csrf_token
    }

    response = requests.post(
        f"{BASE_URL}/files/",
        headers=headers,
        cookies=cookies,
        files={"file": (file.name, file, file.type)}
    )
    response.raise_for_status()
    return response.json()
