import requests
import os
from dotenv import load_dotenv

load_dotenv() 

client_id = os.getenv("Client-id")
client_secret = os.getenv("Client-secret")
polar_code = os.getenv("code")
access_token = os.getenv("access_token")

respons = requests.get(
    "https://www.polaraccesslink.com/v3/exercises",
    headers = {
        "Authorization": f"Bearer {access_token}"
    },
    params={
        "samples": "true",
        "zones": "true"
    }
)

print(respons.status_code)
print(respons.text)