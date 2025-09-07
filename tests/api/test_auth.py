import pytest

@pytest.mark.order(1)
@pytest.mark.dependency(name="auth_token",scope="session")
def test_create_token(api_client):
    response = api_client.create_token()
    assert response.status == 200
    token = response.json()["token"]
    with open("./data/api_data.txt",'w') as file:
        file.write(token)
    assert token is not None