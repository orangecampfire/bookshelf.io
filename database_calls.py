import sqlite3

def add_book(title, author, status):
    
    try: 
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()
        
        cursor.execute("""
        INSERT INTO bookshelf(title, author, status)
        VALUES (?, ?, ?)
        """, (title, author, status))

        connection.commit()
        connection.close()

    except sqlite3.Error as error:
        print("Database error:", error)


def select_all():
    try:
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()
        cursor.execute("""SELECT * FROM bookshelf""")  
        rows = cursor.fetchall() 
        return rows       
    
    except sqlite3.Error as error:
        print("Database error:", error)
        return []

def delete_book(book_id):
    try:
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()
        cursor.execute("""DELETE FROM bookshelf WHERE id = ?""", (book_id,))        
        rows = cursor.fetchall() 
        connection.commit()
        connection.close()
        return rows       
            
    except sqlite3.Error as error:
            print("Database error:", error)

