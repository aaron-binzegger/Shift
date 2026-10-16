import requests
import os
from dotenv import load_dotenv

load_dotenv() 

client_id = os.getenv("Client-id")
client_secret = os.getenv("Client-secret")
polar_code = os.getenv("code")
access_token = os.getenv("access_token")

print(client_id, client_secret, polar_code)

respons = requests.post(
    "https://www.polaraccesslink.com/v3/users",
    headers = {
        "Authorization": f"Bearer {access_token}"
    },
    json={
        "member-id": "aaron"
    }
)

print(respons.status_code)
print(respons.text)