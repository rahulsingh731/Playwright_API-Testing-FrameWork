import pytest
import utils.config as config
from utils.api_client import RestfulBookerAPI
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def api_client():
    with sync_playwright() as p:
        request_context = p.request.new_context(base_url=config.BASE_URL)
        yield RestfulBookerAPI(request_context)
        request_context.dispose()

@pytest.fixture
def booking_payload():
    return {
        "firstname": "Rahul",
        "lastname": "Singh",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-09-05",
            "checkout": "2025-09-10"
        },
        "additionalneeds": "Breakfast"
    }
@pytest.fixture
def update_payload():
    return {
        "firstname": "Ramesh",
        "lastname": "Singh Babu",
        "totalprice": 150,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2025-09-15",
            "checkout": "2025-09-11"
        },
        "additionalneeds": "Lunch"
    }
@pytest.fixture
def get_token():
    try:
        with open("./data/api_data.txt",'r') as file:
            return file.readline()
    except:
        print("File not found or Token missing")

@pytest.fixture
def get_bookId():
    try:
        with open("./data/bookingIds.txt",'r') as file:
            return int(file.readline())
    except:
        print("File not found or Id not found")
    