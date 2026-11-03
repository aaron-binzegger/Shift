import requests
import os
from dotenv import load_dotenv
import json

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

print(respons.text)

api_respons = json.loads(respons.text)
exercise = api_respons[0]
samples = exercise["samples"]
sample_list = samples[0]
data = sample_list["data"]
data_str = data.split(",")
data_int = [int(item) for item in data_str]
print(data_int)
