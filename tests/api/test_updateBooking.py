import pytest

@pytest.mark.order(3)
@pytest.mark.dependency(name="update_booking", depends=["auth_token","create_booking"],scope="session")
def test_updateBooking(api_client,update_payload,get_token,get_bookId):
    response = api_client.update_booking(get_bookId,get_token,update_payload)
    assert response.status == 200