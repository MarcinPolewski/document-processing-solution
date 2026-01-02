import requests

BASE_URL = "http://localhost:8000/uploadFile"

def test_upload_success():
    payload = {
        "filename": "test.txt",
        "file": b"hello world".decode("utf-8")
    }

    r = requests.post(BASE_URL, json=payload)

    assert r.status_code == 201
    assert "url" in r.json()


def test_upload_invalid_argument():
    payload = {
        "filename": "",
        "file": ""
    }

    r = requests.post(BASE_URL, json=payload)

    assert r.status_code == 400