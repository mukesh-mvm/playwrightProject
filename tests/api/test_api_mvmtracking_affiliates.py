import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://offer.mvmtracking.com/api/affiliates/getAllAffiliate"
TOKEN = os.getenv("MVM_API_TOKEN")


def get_headers():
    assert TOKEN, "MVM_API_TOKEN environment variable is not set"
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/json",
    }


def test_status_code_authenticated():
    response = requests.get(BASE_URL, headers=get_headers())
    assert response.status_code == 200


def test_response_is_json():
    response = requests.get(BASE_URL, headers=get_headers())
    assert "application/json" in response.headers.get("Content-Type", "")


def test_response_structure():
    response = requests.get(BASE_URL, headers=get_headers())
    affiliates = response.json()
    assert isinstance(affiliates, list)
    assert affiliates, "Affiliates list should not be empty"


def test_affiliates_have_required_fields():
    response = requests.get(BASE_URL, headers=get_headers())
    affiliates = response.json()

    for aff in affiliates:
        # 🔑 Always present
        assert "_id" in aff
        assert "affiliateName" in aff
        assert isinstance(aff["affiliateName"], str)

        assert "status" in aff

        # 🧩 Optional / data-dependent fields
        if "companyAddress" in aff:
            assert isinstance(aff["companyAddress"], str)

        if "email" in aff:
            assert isinstance(aff["email"], str)

        if "manager" in aff and aff["manager"]:
            assert "name" in aff["manager"]
            assert "email" in aff["manager"]
