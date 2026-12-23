import customtkinter as ctk
from tkinter import filedialog
from tkinter import ttk
import csv_handling
import database_calls
from database_calls import add_book
 
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Application(ctk.CTkFrame):

    def __init__(self, master=None):
        super().__init__(master)

        self.pack(fill="both", expand=True)

        self.createWidgets()
        self.refresh_books()
        self.editing_book_id = None
        self.sort_reverse = {}

    def createWidgets(self):

        self.create_home_screen()
        self.create_library_screen()
        self.create_add_book_screen()

        self.show_home()
        
    def show_home(self):

        self.hide_screens()
        self.home_frame.pack(fill="both", expand=True)

    def create_home_screen(self):

        self.home_frame = ctk.CTkFrame(self)
       

        ctk.CTkLabel(
            self.home_frame,
            text="My Bookshelf",
            font=("Arial", 32, "bold")
        ).pack(pady=50)

        ctk.CTkButton(
            self.home_frame,
            text="Enter Library",
            command=self.show_library
        ).pack(pady=20)

    def create_library_screen(self):

        self.library_frame = ctk.CTkFrame(self)

        self.library_frame.grid_columnconfigure(0, weight=1)
        self.library_frame.grid_columnconfigure(1, weight=1)
        self.library_frame.grid_rowconfigure(3, weight=1)

        self.search_frame = ctk.CTkFrame(self.library_frame, fg_color="transparent")
        self.search_frame.grid(row=2, column=0, columnspan=2)
#$#######################################
# Debug library_frame rows
        # ctk.CTkLabel(self.library_frame, text="ROW 0").grid(row=0, column=0)
        # ctk.CTkLabel(self.library_frame, text="ROW 1").grid(row=1, column=0)
        # ctk.CTkLabel(self.library_frame, text="ROW 2").grid(row=2, column=0)
        # ctk.CTkLabel(self.library_frame, text="ROW 3").grid(row=3, column=0)
        # ctk.CTkLabel(self.library_frame, text="ROW 4").grid(row=4, column=0)

############################################


        ###### ROW 0 ######
        ctk.CTkLabel(
        self.library_frame, text="Library", font=("Arial", 28, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(20,60))

        ###### ROW 1 ######
        ctk.CTkButton(self.library_frame, text="Import From CSV", command=self.import_csv).grid(row=1,column=0,sticky="w")
        
        ctk.CTkButton(self.library_frame, text="Add Book", command=self.show_add_book).grid(row=1, column=1, sticky="e")


        ###### ROW 2 ######
        ctk.CTkButton(self.library_frame, text="Export to CSV", state="disabled").grid(row=2,column=0, pady = (10), sticky = "w")

        ctk.CTkButton(self.library_frame, text="Edit Selection", command=self.edit_book
        ).grid(row=2, column=1, sticky="e")

        ###### ROW 3 ######
        self.search_entry = ctk.CTkEntry(self.search_frame, width=150, placeholder_text="Search")
        self.search_entry.grid(row=2, column=0)
        self.search_entry.bind("<KeyRelease>", lambda event: self.search())
        #ctk.CTkButton(self.search_frame, text="Go", command=self.search).grid(row=3, column=0, pady = 10)
        ###### ROW 4 ######
    
        ctk.CTkButton(self.library_frame, text="Delete Selection", command=self.confirm_delete
        ).grid(row=4, column=1, sticky="e")

        self.details_button = ctk.CTkButton(self.library_frame, text="Details", command=self.show_details,state="disabled")
        self.details_button.grid(row=4, column=1, sticky="w")

        ctk.CTkButton(
        self.library_frame,text="Back to Home",command=self.show_home).grid(row=4,column=0, sticky="w")
        
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 14), rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 16, "bold"))

        self.book_table = ttk.Treeview(
        self.library_frame,
        columns=("ID", "Title", "Author", "Status"), show="headings")
        self.book_table.heading("ID", text="ID", anchor='w', command=lambda: self.sort_column("ID"))
        self.book_table.heading("Title", text="Title", command=lambda: self.sort_column("Title"))
        self.book_table.heading("Author", text="Author", command=lambda: self.sort_column("Author"))
        self.book_table.heading("Status", text="Status", anchor="w", command=lambda: self.sort_column("Status"))
        
        self.book_table.column("ID", width=60, anchor='w', stretch=False)
        self.book_table.column("Title", width=500, stretch=False)
        self.book_table.column("Author", width=250, stretch=False)
        self.book_table.column("Status", anchor='w', stretch=False)


        self.book_table.grid(row=3,column=0,columnspan=2, sticky="nsew", padx=20, pady=20)
        self.book_table.bind("<<TreeviewSelect>>", self.enable_details_button)

    def show_library(self):

        self.editing_book_id = None
        self.add_book_title.configure(text="Add Book")
        self.add_book_button.configure(text="Add Book")
        self.title_entry.delete(0, "end")
        self.author_entry.delete(0, "end")
        self.status_menu.set("Completed")

        self.hide_screens()
        self.library_frame.pack(fill="both", expand=True, padx=20,pady=20)

    def create_add_book_screen(self):

        self.add_book_frame = ctk.CTkFrame(self)
        self.add_book_frame.grid_columnconfigure(0, weight=1)
        self.add_book_frame.grid_columnconfigure(1, weight=1)
        self.add_book_frame.grid_rowconfigure(6, weight=1)

        self.add_book_title = ctk.CTkLabel(self.add_book_frame, text="Add Book", font=("Arial", 28, "bold"))
        self.add_book_title.grid(row=0, column=0,columnspan=2,pady=(20, 60))

        self.form_frame = ctk.CTkFrame(self.add_book_frame, fg_color="transparent")
        self.form_frame.grid(row=1, column=0, columnspan=2)

        self.ab_title = ctk.CTkLabel(self.form_frame, text="Title")
        self.ab_title.grid(row=0, column=0, padx=10, pady=10)

        self.title_entry = ctk.CTkEntry(self.form_frame, width=300)
        self.title_entry.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(self.form_frame,text="Author").grid(row=1, column=0, padx=10, pady=10)
        self.author_entry = ctk.CTkEntry(self.form_frame, width=300)
        self.author_entry.grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkLabel(self.form_frame,text="Status").grid(row=2,column=0,columnspan=2,pady=(10, 5))
        self.status_menu = ctk.CTkOptionMenu(
        self.form_frame, values=["Completed", "Reading", "Not Started"])
        self.status_menu.grid(row=3, column=0, columnspan=2, pady=(0, 20))

        self.add_book_button = ctk.CTkButton( self.add_book_frame, text="Add Book", command=self.save_book)
        self.add_book_button.grid(row=2, column=0, columnspan=2, pady=(0,20))

        ctk.CTkButton(
        self.add_book_frame, text="Back to Library", command=self.show_library
        ).grid(row=6, column=0, sticky="sw", padx=20, pady=20)

    def show_add_book(self):
            if self.editing_book_id is None:
                self.add_book_title.configure(text="Add Book")
                self.add_book_button.configure(text="Add Book")

            self.hide_screens()
            self.add_book_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def save_book(self):
        
        title = self.title_entry.get()
        author = self.author_entry.get()
        status = self.status_menu.get()

        book = {
                "book_id": "",
                "title": title,
                "author": author,
                "author_lf": "",
                "additional_authors": "",
                "status": status,
                "isbn": "",
                "isbn13": "",
                "publisher": "",
                "binding": "",
                "pages": 0,
                "year_published": 0,
                "original_publication_year": 0,
                "my_rating": 0,
                "date_read": "",
                "date_added": "",
                "bookshelves": "",
                "bookshelves_positions": "",
                "exclusive_shelf": "",
                "review": "",
                "spoiler": "",
                "private_notes": "",
                "read_count": 0,
                "owned_copies": 0}

        if self.editing_book_id is None:    
            add_book(book)
        else:
            database_calls.update_book(book)
            
            self.editing_book_id = None

        self.refresh_books()

        self.title_entry.delete(0, "end")
        self.author_entry.delete(0, "end")

        self.show_library()

    def confirm_delete(self):
        selected = self.book_table.selection()
        print(self.book_table.selection())

        if not selected:
            return
        
        confirm_window = ctk.CTkToplevel(self)
        confirm_window.geometry("300x200")
        confirm_window.after(100, lambda: confirm_window.focus_force())

        values = self.book_table.item(selected[0])["values"]

        title = values[1]

        ctk.CTkLabel(confirm_window, text=f"Delete {title}?").pack(pady=20)
        ctk.CTkButton(confirm_window, text="Yes", command=lambda: [self.delete_book(),confirm_window.destroy()]).pack()
        ctk.CTkButton(confirm_window, text="No", command= confirm_window.destroy).pack()

    def delete_book(self):
        
        selected = self.book_table.selection()
        values = self.book_table.item(selected[0])["values"]
        book_id = values[0]
        print(book_id)
        database_calls.delete_book(book_id)
        self.refresh_books()

    def refresh_books(self):

        for item in self.book_table.get_children():
            self.book_table.delete(item)

        books = database_calls.select_all()

        for book in books:
            self.book_table.insert("", "end", values=book)


    def hide_screens(self):
        self.home_frame.pack_forget()
        self.library_frame.pack_forget()
        self.add_book_frame.pack_forget()
    
    def import_csv(self):

        file_path = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV Files", "*.csv")])

        if not file_path:
            return
        
        print(file_path)

        books = csv_handling.import_gr_csv(file_path)
        
        for book in books:
            database_calls.add_book(book)

        self.refresh_books()

    def edit_book(self):
        selected = self.book_table.selection()

        if not selected:
            return
        
        self.add_book_title.configure(text="Edit Book")

        self.add_book_button.configure(text="Save Changes")

        values = self.book_table.item(selected[0])["values"]
        self.editing_book_id = values[0]

        self.title_entry.delete(0, "end")
        self.title_entry.insert(0, values[1])

        self.author_entry.delete(0, "end")
        self.author_entry.insert(0, values[2])

        self.status_menu.set(values[3])
        self.show_add_book()

    def sort_column(self, column):
        data = []

        for item in self.book_table.get_children():
            if column == "ID":
                value = int(self.book_table.set(item, column))
            else:
                value = self.book_table.set(item, column)
            data.append((value, item))

        reverse = self.sort_reverse.get(column, False)
        data.sort(reverse=reverse)
        self.sort_reverse[column] = not reverse

        for index, (_, item) in enumerate(data):
            self.book_table.move(item, "", index)

    def search(self):

        search_term = self.search_entry.get()

        if search_term == "":
            self.refresh_books()
            return

        books = database_calls.search_books(search_term)

        for item in self.book_table.get_children():
            self.book_table.delete(item)

        for book in books:
            self.book_table.insert("", "end", values=book)

    def enable_details_button(self, event):

        selected = self.book_table.selection()

        if selected:
            self.details_button.configure(state="normal")
        else:
            self.details_button.configure(state="disabled")

    def show_details(self):

        selected = self.book_table.selection()

        if not selected:
            return

        values = self.book_table.item(selected[0])["values"]
        book_id = values[0]
        book = database_calls.get_book(book_id)
        details_window = ctk.CTkToplevel(self)
        details_window.geometry("600x500")
        details_window.after(
            100, lambda: details_window.focus_force())

        print(book)
        print(type(book))

        ctk.CTkLabel(details_window,text=f"Book Details", font=("Arial", 28)).pack()

        ctk.CTkLabel(details_window,text=f"Title: {book['title']}").pack()
        ctk.CTkLabel(details_window,text=f"Author: {book["author"]}").pack()
        ctk.CTkLabel(details_window,text=f"Status: {book["status"]}").pack()
        ctk.CTkLabel(details_window,text=f"Goodreads ID: {book["book_id"]}").pack()
        ctk.CTkLabel(details_window,text=f"ISBN: {book["isbn"]}").pack()
        ctk.CTkLabel(details_window,text=f"ISBN13: {book["isbn13"]}").pack()
        ctk.CTkLabel(details_window,text=f"Publisher: {book["publisher"]}").pack()
        ctk.CTkLabel(details_window,text=f"Year published: {book["year_published"]}").pack()
        ctk.CTkLabel(details_window,text=f"Original year published: {book["original_publication_year"]}").pack()
        ctk.CTkLabel(details_window,text=f"Date added: {book["date_added"]}").pack()
        ctk.CTkLabel(details_window,text=f"Your rating: {book["my_rating"]}").pack()
        ctk.CTkLabel(details_window,text=f"Review: {book["review"]}",wraplength=500,justify="left").pack()
        ctk.CTkLabel(details_window,text=f"Spoiler: {book["spoiler"]}").pack()

