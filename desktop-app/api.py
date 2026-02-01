import requests

API_URL = "http://127.0.0.1:8000/api/upload/"

def upload_csv(file_path):
    with open(file_path, "rb") as f:
        response = requests.post(
            API_URL,
            files={"file": f}
        )

    if response.status_code != 200:
        print("Backend error:", response.text)
        return None

    return response.json()

