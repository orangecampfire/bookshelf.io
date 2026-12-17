import sqlite3
import database_calls as database_calls
import gui as gui


def connect():
    try:
        connection = sqlite3.connect("books.db")
        print("Connection Successful")

        cursor = connection.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS bookshelf (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        status TEXT)
 """)        
        connection.commit()
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        print(cursor.fetchall())


    except sqlite3.Error as error:
        print("Database error:", error)
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
            print("Database connection closed")

connect()
print(database_calls.select_all())