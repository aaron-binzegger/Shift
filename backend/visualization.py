import sqlite3 
import matplotlib as plt

connection = sqlite3.connect('shift.db')
cursor = connection.cursor()

cursor.execute("SELECT id FROM trainings_data")
inhalt = cursor.fetchall()
erstes = inhalt[4]
id = erstes[0]
print(id)

cursor.execute("SELECT hr_samples FROM trainings_data WHERE id = ?", (id,))
data = cursor.fetchall()
print(len(data))
data_list = data[0]
data_string = data_list[0]
data_values = data_string.split(',')
data_int = [int(item) for item in data_values]
print(data_int)

connection.close()