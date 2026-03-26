import sqlite3


class Database:
    def __init__(self):
        # Establish a connection to the SQLite database file
        # If the file doesn't exist, SQLite will create it automatically
        with sqlite3.connect("my_database.db") as connection:
            cursor = connection.cursor()

            # Create the 'tasks' table if it doesn't already exist
            # id: FLOAT (using timestamp), name: TEXT, description: TEXT
            # PRIMARY KEY ensures that each ID is unique
            cursor.execute(
                "CREATE TABLE IF NOT EXISTS tasks (id FLOAT PRIMARY KEY, name TEXT, description TEXT)"
            )
            # Note: The 'with' block handles the closing of the connection automatically
