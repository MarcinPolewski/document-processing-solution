import requests
import jwt
import streamlit as st


BASE_URL = "http://api_gateway:8080"


def get_user_files(session: requests.Session, user_id: str, token, cookies):
    csrf_token = cookies.get("csrf_token")
    headers = {
        "Authorization": f"Bearer {token}",
        "X-CSRF-Token": csrf_token
    }
    response = session.get(f"{BASE_URL}/files/{user_id}", headers=headers)
    response.raise_for_status()
    filename_list = [file["original_filename"] for file in response.json()]
    return filename_list


def get_user_id_from_token(session: requests.Session):
    token = session.get("token")
    if not token:
        return None

    try:
        payload = jwt.decode(token, options={"verify_signature": False})
        user_id = payload.get("user_id") or payload.get("sub")
        return user_id
    except Exception as e:
        st.error(f"Nie udało się odczytać user_id z tokena: {e}")
        return None
