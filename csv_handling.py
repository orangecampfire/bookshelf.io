import csv
from tkinter import filedialog

def clean_isbn(value):

    return value.replace('="', '').replace('"', '')


def import_gr_csv(file_path):

    books = []

    status_map = {
        "read": "Completed",
        "currently-reading": "Reading",
        "to-read": "Not Started"
    }

    with open(file_path, newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        print(reader.fieldnames)

        for row in reader:
            print(row)

            shelf = row["Exclusive Shelf"].strip().lower()

            book = {

                "book_id": row["Book Id"],

                "title": row["Title"],
                "author": row["Author"],

                "author_lf": row["Author l-f"],
                "additional_authors": row["Additional Authors"],

                "status": status_map.get(shelf, "Not Started"),

                "isbn": clean_isbn(row["ISBN"]),
                "isbn13": clean_isbn(row["ISBN13"]),

                "publisher": row["Publisher"],
                "binding": row["Binding"],

                "pages": row["Number of Pages"],

                "year_published": row["Year Published"],
                "original_publication_year": row["Original Publication Year"],

                "my_rating": row["My Rating"],

                "date_read": row["Date Read"],
                "date_added": row["Date Added"],

                "bookshelves": row["Bookshelves"],
                "bookshelves_positions": row["Bookshelves with positions"],

                "exclusive_shelf": row["Exclusive Shelf"],

                "review": row["My Review"],
                "spoiler": row["Spoiler"],
                "private_notes": row["Private Notes"],

                "read_count": row["Read Count"],
                "owned_copies": row["Owned Copies"]
            }
            print(book)

            books.append(book)

    return books

#import_gr_csv("""C:/Users/A117944/Documents/Python/goodreads_library_export.csv""")

