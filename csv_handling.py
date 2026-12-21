import csv
from tkinter import filedialog

def import_gr_csv(filepath):

    books = []

    status_map = {
        "read": "Completed",
        "currently-reading": "Reading",
        "to-read": "Not Started"
    }


    with open(filepath, newline="", 
    encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            title =  row["Title"]
            author = row["Author"]
            shelf = row["Exclusive Shelf"].strip().lower()
            print(f"Title: {title}\n Author: {author}\n Shelf: {shelf}")

            status = status_map.get(
                shelf,
                "Not Started")

            books.append((title, author, status))
    
    return books

def export_csv():
    pass