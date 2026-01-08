import requests

BASE_URL = "https://api.top5shots.com/blogs"


def test_get_blogs_status_code():
    """
    Verify that GET /blogs returns status 200
    """
    response = requests.get(BASE_URL)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"


def test_get_blogs_content_type():
    """
    Check that Content-Type is JSON
    """
    response = requests.get(BASE_URL)
    assert "application/json" in response.headers.get("Content-Type", ""), \
        "Response is not JSON"


def test_blogs_return_list():
    """
    Confirm that the root of JSON is a list of blogs
    """
    response = requests.get(BASE_URL)
    data = response.json()
    assert isinstance(data, list), "Expected JSON array"


def test_blogs_have_required_fields():
    """
    Ensure each blog item contains expected keys
    """
    response = requests.get(BASE_URL)
    blogs = response.json()
    for blog in blogs:
        assert "id" in blog, "Missing id"
        assert "title" in blog, "Missing title"
        assert "description" in blog, "Missing description"
        assert "slug" in blog, "Missing slug"
        # Add more required fields as needed
