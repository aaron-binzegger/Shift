import sqlite3 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def hr_graph(training):
    connection = sqlite3.connect('shift.db')
    cursor = connection.cursor()

    cursor.execute("SELECT id FROM trainings_data")
    inhalt = cursor.fetchall()
    erstes = inhalt[training]
    trainings_id = erstes[0]
    print(trainings_id)

    cursor.execute("SELECT hr_samples FROM trainings_data WHERE id = ?", (trainings_id,))
    data = cursor.fetchall()
    print(len(data))
    data_list = data[0]
    data_string = data_list[0]
    data_values = data_string.split(',')
    data_int = [int(item) for item in data_values]
    dictionary = {"hr_data": data_int}
    connection.close()

    return dictionary

@app.get("/hr/data/{training}")
def graph(training: int):
    return hr_graph(training)
    