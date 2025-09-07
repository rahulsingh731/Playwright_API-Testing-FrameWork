from playwright.sync_api import Playwright, APIRequestContext, Request, APIResponse
import utils.config as config

class RestfulBookerAPI:
    def __init__(self,request:APIRequestContext):
        self.request = request
        self.base_url = config.BASE_URL
    
    def create_token(self):
        response = self.request.post(f"{self.base_url}/auth",
            data={"username": config.USERNAME, "password": config.PASSWORD})
        return response
    
    def create_booking(self, payload):
        return self.request.post(f"{self.base_url}/booking", data=payload)

    def get_booking(self, booking_id):
        return self.request.get(f"{self.base_url}/booking/{booking_id}")

    def update_booking(self, booking_id, token, payload):
        return self.request.put(
            f"{self.base_url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            data=payload
        )

    def delete_booking(self, booking_id, token):
        return self.request.delete(
            f"{self.base_url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"}
        )
