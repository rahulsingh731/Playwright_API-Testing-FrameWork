import pytest

@pytest.mark.order(4)
@pytest.mark.dependency(depends=["update_booking"],scope="session",always_run=True)
def test_getBooking(api_client,get_bookId):
    response = api_client.get_booking(get_bookId)
    assert response.json()["firstname"] == "Ramesh"