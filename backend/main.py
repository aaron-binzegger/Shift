import requests
import os
from dotenv import load_dotenv
import json
import sqlite3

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

print("Status Code:", respons.status_code)
api_respons = json.loads(respons.text)

connection = sqlite3.connect('shift.db')
cursor = connection.cursor()

for exercise in api_respons:
    ex_id = exercise ["id"]
    start_time = exercise ["start_time"]
    hr = exercise ["heart_rate"]
    avg_hr = hr ["average"]
    max_hr = hr ["maximum"]
    hr_z = exercise ["heart_rate_zones"]
    hr_zones = json.dumps(hr_z)
    sample = exercise ["samples"]
    data = sample [0]
    hr_data = data ["data"]
    

    insert_query = """
        INSERT OR IGNORE INTO trainings_data (id, start_time, avg_hr, max_hr, hr_zones, hr_samples)
        VALUES (?,?,?,?,?,?)
    """
    cursor.execute(insert_query, (ex_id, start_time, avg_hr, max_hr, hr_zones, hr_data))

connection.commit()
connection.close()

print("Succesful!")


