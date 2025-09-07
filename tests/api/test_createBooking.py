import pytest

@pytest.mark.order(2)
@pytest.mark.dependency(name="create_booking")
def test_create_token(api_client,booking_payload):
    response = api_client.create_booking(booking_payload)
    assert response.status == 200
    body = response.json()
    assert body["booking"]["firstname"] == booking_payload["firstname"]
    assert "bookingid" in body

    with open("./data/bookingIds.txt",'w+') as file:
        file.write(str(body["bookingid"]))