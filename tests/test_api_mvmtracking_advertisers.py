import os
import requests
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

BASE_URL = "https://offer.mvmtracking.com/api/advertisers/getAll"

# ✅ FIX: correct env variable name
TOKEN = os.getenv("MVM_API_TOKEN")


def get_headers():
    assert TOKEN, "MVM_API_TOKEN environment variable is not set"
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/json"
    }


def test_status_code_authenticated():
    response = requests.get(BASE_URL, headers=get_headers())
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"


def test_response_is_json():
    response = requests.get(BASE_URL, headers=get_headers())
    assert "application/json" in response.headers.get(
        "Content-Type", ""
    )


def test_response_structure():
    response = requests.get(BASE_URL, headers=get_headers())
    data = response.json()
    assert isinstance(data, (list, dict))


def test_advertisers_have_required_fields():
    response = requests.get(BASE_URL, headers=get_headers())
    data = response.json()

    advertisers = data.get("data", data) if isinstance(data, dict) else data
    assert advertisers, "Advertisers list should not be empty"

    for adv in advertisers:
        assert "_id" in adv or "id" in adv
        assert "name" in adv
        assert "status" in adv
