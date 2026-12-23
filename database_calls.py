import sqlite3

def add_book(book):

    try:
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO bookshelf (
            book_id,
            title,
            author,
            author_lf,
            additional_authors,
            status,
            isbn,
            isbn13,
            publisher,
            binding,
            pages,
            year_published,
            original_publication_year,
            my_rating,
            date_read,
            date_added,
            bookshelves,
            bookshelves_positions,
            exclusive_shelf,
            review,
            spoiler,
            private_notes,
            read_count,
            owned_copies
        )
        VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
        """,
        (
            book["book_id"],
            book["title"],
            book["author"],
            book["author_lf"],
            book["additional_authors"],
            book["status"],
            book["isbn"],
            book["isbn13"],
            book["publisher"],
            book["binding"],
            book["pages"],
            book["year_published"],
            book["original_publication_year"],
            book["my_rating"],
            book["date_read"],
            book["date_added"],
            book["bookshelves"],
            book["bookshelves_positions"],
            book["exclusive_shelf"],
            book["review"],
            book["spoiler"],
            book["private_notes"],
            book["read_count"],
            book["owned_copies"]
        ))

        connection.commit()
        connection.close()

    except sqlite3.Error as error:
        print("Database error:", error)


def select_all():
    try:
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()
        cursor.execute("""SELECT 
                        id,
                        title,
                        author,
                        status 
                        FROM bookshelf""")  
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

def update_book(id, title, author, status):
    try:
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()

        cursor.execute("""
        UPDATE bookshelf
        SET title = ?, author = ?, status = ?
        WHERE id = ?
        """, (title, author, status, id))

        connection.commit()
        connection.close()

    except sqlite3.Error as error:
        print("Database error:", error)            

def search_books(search_term):
    try:
            connection = sqlite3.connect("books.db")
            cursor = connection.cursor()
    
            cursor.execute("""
            SELECT 
            id,
            title,
            author,
            status FROM bookshelf
            WHERE title LIKE ? OR author LIKE ? OR status LIKE ?
            """, (f"%{search_term}%",
                  f"%{search_term}%",
                  f"%{search_term}%"))
    
            rows = cursor.fetchall()
            connection.close()

            return rows
    except sqlite3.Error as error:
            print("Database error:", error) 

def get_book(book_id):
    try:
        connection = sqlite3.connect("books.db")
        cursor = connection.cursor()
        cursor.execute("""SELECT * FROM bookshelf WHERE id = ? """, (book_id,))  
        row = cursor.fetchone()

        book = {
            "id": row[0],
            "book_id": row[1],
            "title": row[2],
            "author": row[3],
            "author_lf": row[4],
            "additional_authors": row[5],
            "status": row[6],
            "isbn": row[7],
            "isbn13": row[8],
            "publisher": row[9],
            "binding": row[10],
            "pages": row[11],
            "year_published": row[12],
            "original_publication_year": row[13],
            "my_rating": row[14],
            "date_read": row[15],
            "date_added": row[16],
            "bookshelves": row[17],
            "bookshelves_positions": row[18],
            "exclusive_shelf": row[19],
            "review": row[20],
            "spoiler": row[21],
            "private_notes": row[22],
            "read_count": row[23],
            "owned_copies": row[24]}

        return book   
    except sqlite3.Error as error:
            print("Database error:", error)
            return []
        

    
