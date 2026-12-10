
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1")

    # Check status code
    assert response.status_code == 200

    # Convert response to JSON
    data = response.json()

    # Check required fields
    assert "title" in data
    assert "userId" in data
