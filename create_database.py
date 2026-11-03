import sqlite3

connection = sqlite3.connect('shift_example.db')

cursor = connection.cursor()

table_creation_query = """
    CREATE TABLE trainings_data (
        id TEXT PRIMARY KEY,
        start_time TEXT,
        avg_hr INTEGER,
        max_hr INTEGER, 
        hr_zones TEXT,
        hr_samples TEXT
        );
        """
rename_table = """ALTER TABLE heart_rate RENAME TO test_table"""

cursor.execute(table_creation_query)

print ("Table is ready!")

connection.close()