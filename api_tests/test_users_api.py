import requests

def test_users_api():
    response = requests.get("https://jsonplaceholder.typicode.com/users")

    assert response.status_code == 200
    assert len(response.json()) > 0

    print("API test passed successfully")

test_users_api()