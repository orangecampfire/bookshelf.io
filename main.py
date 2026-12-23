import sqlite3
import database_calls as database_calls
import gui as gui
import customtkinter as ctk
 
def initialize_database():
    try:
        connection = sqlite3.connect("books.db")
        print("Connection Successful")

        cursor = connection.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS bookshelf (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER,
            title TEXT,
            author TEXT,
            author_lf TEXT,
            additional_authors TEXT,
            status TEXT,
            isbn TEXT,
            isbn13 TEXT,
            publisher TEXT,
            binding TEXT,
            pages INTEGER,
            year_published INTEGER,
            original_publication_year INTEGER,
            my_rating REAL,
            date_read TEXT,
            date_added TEXT,
            bookshelves TEXT,
            bookshelves_positions TEXT,
            exclusive_shelf TEXT,
            review TEXT,
            spoiler TEXT,
            private_notes TEXT,
            read_count INTEGER,
            owned_copies INTEGER)""")        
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

initialize_database()
root = ctk.CTk()

root.title("Bookshelf")
root.geometry("700x720")
root.resizable(False, False)
app = gui.Application(master=root)

root.mainloop()
