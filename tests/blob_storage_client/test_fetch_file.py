import requests

BASE_URL = "http://localhost:8000"
UPLOAD_ENDPOINT = "/uploadFile"
FETCH_ENDPOINT = "/fetchFile"


def test_fetch_file_returns_same_content():
    original_content = b"hello world"
    filename = "test.txt"

    # ===== upload =====
    upload_response = requests.post(
        BASE_URL + UPLOAD_ENDPOINT,
        files={"file": (filename, original_content, "text/plain")},
        data={"filename": filename},
        timeout=5,
    )

    assert upload_response.status_code == 201, upload_response.text

    # ===== fetch =====
    fetch_response = requests.get(
        BASE_URL + FETCH_ENDPOINT,
        params={"filename": filename},
        timeout=5,
    )

    assert fetch_response.status_code == 200, fetch_response.text

    payload = fetch_response.json()
    assert "file" in payload

    fetched_content = payload["file"]

    # if stored as string
    if isinstance(fetched_content, str):
        fetched_content = fetched_content.encode()

    assert fetched_content == original_content