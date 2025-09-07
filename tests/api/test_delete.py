import pytest

@pytest.mark.order(5)
def test_delete(api_client,get_token,get_bookId):
    response = api_client.delete_booking(get_bookId,get_token)
    print(response)
    assert response.status == 201
