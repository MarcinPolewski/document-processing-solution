# import requests

# BASE_URL = "http://localhost:8000/uploadFile"

# def test_upload_success():
#     payload = {
#         "filename": "test.txt",
#         "file": b"hello world".decode("utf-8")
#     }

#     r = requests.post(BASE_URL, json=payload)

#     assert r.status_code == 201
#     assert "url" in r.json()
#     assert r.json()['url'] == "http://azurite:10000/devstoreaccount1/zprp/test.txt"


# def test_upload_invalid_argument():
#     payload = {
#         "filename": "",
#         "file": ""
#     }

#     r = requests.post(BASE_URL, json=payload)

#     assert r.status_code == 400

import requests

BASE_URL = "http://localhost:8000"
UPLOAD_ENDPOINT = "/uploadFile"


def test_upload_file_success():
    file_bytes = b"hello world"
    filename = "test.txt"

    files = {
        "file": ("test.txt", file_bytes, "text/plain"),
    }
    data = {
        "filename": filename,
    }

    response = requests.post(
        BASE_URL + UPLOAD_ENDPOINT,
        files=files,
        data=data,
        timeout=5,
    )

    assert response.status_code == 201, response.text

    payload = response.json()
    assert "url" in payload
    assert isinstance(payload["url"], str)


def test_upload_file_missing_filename_returns_422():
    files = {
        "file": ("test.txt", b"hello world", "text/plain"),
    }

    response = requests.post(
        BASE_URL + UPLOAD_ENDPOINT,
        files=files,
        timeout=5,
    )

    assert response.status_code == 422


def test_upload_file_missing_file_returns_422():
    response = requests.post(
        BASE_URL + UPLOAD_ENDPOINT,
        data={"filename": "x.txt"},
        timeout=5,
    )

    assert response.status_code == 422