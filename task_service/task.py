import time
import sqlite3


class TaskService:
    def __init__(
        self,
    ):
        self.db_name = "my_database.db"

    def _get_connection(self):
        """Creates and returns a database connection with Row Factory enabled."""
        connection = sqlite3.connect(self.db_name)
        # Allows accessing columns by name instead of index (e.g., row['name'])
        connection.row_factory = sqlite3.Row
        return connection

    def add_task(self, name, description):
        """Inserts a new task using a timestamp as a unique ID."""
        with self._get_connection() as connection:
            cursor = connection.cursor()

            # Using placeholders (?) to prevent SQL Injection
            cursor.execute(
                "INSERT INTO tasks (id, name, description) VALUES (?, ?, ?)",
                (time.time(), name, description),
            )
            connection.commit()

    def get_tasks_count(self):
        """Returns the total number of tasks without loading them into memory."""
        with self._get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM tasks")
            return cursor.fetchone()[0]

    def get_all_tasks(self):
        """Yields tasks one by one as dictionaries using a Generator."""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM tasks")
                rows = cursor.fetchall()
                for row in rows:
                    print(dict(row))
                    yield dict(row)

        except sqlite3.Error as e:
            print(e)

    def update_task(self, id, updated_name):
        """Updates the name of a specific task by its ID."""
        try:
            # Connect to the database using a context manager
            with self._get_connection() as connection:
                cursor = connection.cursor()
                # Prepare the UPDATE query with placeholders
                query = "UPDATE tasks SET name = ? WHERE id = ?"

                # Execute the query with a tuple of values
                cursor.execute(query, (updated_name, id))
                connection.commit()
                # Returns the count of rows modified (1 if found, 0 if not)
                return cursor.rowcount

        except sqlite3.Error as e:
            print(f"An error occurred: {e}")

    def delete_task(self, id):
        """Deletes a task from the database by ID."""
        try:
            with self._get_connection() as connection:
                cursor = connection.cursor()
                delete_query = "DELETE FROM tasks WHERE id = ?"
                cursor.execute(delete_query, (id,))
                connection.commit()
                return cursor.rowcount

        except sqlite3.Error as e:
            print(f"An error occurred: {e}")
