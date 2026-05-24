import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("API_KEY")

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def post(endpoint, payload=None):
    return requests.post(
        f"{BASE_URL}{endpoint}",
        headers=HEADERS,
        json=payload
    )

def get(endpoint, params=None):
    return requests.get(
        f"{BASE_URL}{endpoint}",
        headers=HEADERS,
        params=params
    )