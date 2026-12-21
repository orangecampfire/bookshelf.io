import customtkinter as ctk
from tkinter import filedialog
from tkinter import ttk
import csv_handling
import database_calls
from database_calls import add_book
from database_calls import select_all


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Application(ctk.CTkFrame):

    def __init__(self, master=None):
        super().__init__(master)

        self.pack(fill="both", expand=True)

        self.createWidgets()
        self.refresh_books()

    def createWidgets(self):

        self.create_home_screen()
        self.create_library_screen()
        self.create_add_book_screen()

        self.show_home()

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
        self.library_frame.grid_rowconfigure(1, weight=1)

        
        ctk.CTkLabel(
            self.library_frame,
            text="Library",
            font=("Arial", 28, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(20,60))

        ctk.CTkButton(self.library_frame, text="Import From CSV (unfinished)", command=self.import_csv).grid(row=0,column=0, sticky = "w")
        ctk.CTkButton(self.library_frame, text="Export to CSV (unfinished)").grid(row=0,column=0, sticky = "sw")

        ctk.CTkButton(self.library_frame, text="Add Book", command=self.show_add_book
        ).grid(row=0, column=1, sticky="e")

        ctk.CTkButton(self.library_frame, text="Delete Selection", command=self.confirm_delete
        ).grid(row=3, column=1, sticky="e")

        ctk.CTkButton(
        self.library_frame,text="Back to Home",command=self.show_home).grid(row=3,column=0, sticky="w")
        
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 14), rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 16, "bold"))

        self.book_table = ttk.Treeview(
        self.library_frame,
        columns=("ID", "Title", "Author", "Status"),
        show="headings")
        self.book_table.heading("ID", text="ID")
        self.book_table.heading("Title", text="Title")
        self.book_table.heading("Author", text="Author")
        self.book_table.heading("Status", text="Status")
        self.book_table.grid(row=1,column=0,columnspan=2, sticky="nsew", padx=20, pady=20)
        
    def show_library(self):

        self.hide_screens()
        self.library_frame.pack(fill="both", expand=True, padx=20,pady=20)

    def create_add_book_screen(self):

        self.add_book_frame = ctk.CTkFrame(self)
        self.add_book_frame.grid_columnconfigure(0, weight=1)
        self.add_book_frame.grid_columnconfigure(1, weight=1)
        self.add_book_frame.grid_rowconfigure(6, weight=1)

        ctk.CTkLabel(self.add_book_frame, text="Add Book", font=("Arial", 28, "bold")
    ).grid(row=0, column=0,columnspan=2,pady=(20, 60))

        self.form_frame = ctk.CTkFrame(self.add_book_frame, fg_color="transparent")
        self.form_frame.grid(row=1, column=0, columnspan=2)

        ctk.CTkLabel(self.form_frame, text="Title").grid(row=0, column=0, padx=10, pady=10)
        self.title_entry = ctk.CTkEntry(self.form_frame, width=300)
        self.title_entry.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(self.form_frame,text="Author").grid(row=1, column=0, padx=10, pady=10)
        self.author_entry = ctk.CTkEntry(self.form_frame, width=300)
        self.author_entry.grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkLabel(self.form_frame,text="Status").grid(row=2,column=0,columnspan=2,pady=(10, 5))
        self.status_menu = ctk.CTkOptionMenu(
        self.form_frame, values=["Completed", "Reading", "Not Started"])
        self.status_menu.grid(row=3, column=0, columnspan=2, pady=(0, 20))


    # Add Book button
        ctk.CTkButton(
        self.add_book_frame,
        text="Add Book",
        command=self.save_book).grid(row=2, column=0, columnspan=2, pady=(0,20))

    # Back button
        ctk.CTkButton(
        self.add_book_frame,
        text="Back to Library",
        command=self.show_library).grid(row=6, column=0, sticky="sw", padx=20, pady=20)

    def show_add_book(self):
            self.hide_screens()
            self.add_book_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def save_book(self):

        title = self.title_entry.get()
        author = self.author_entry.get()
        status = self.status_menu.get()
        
        add_book(title, author, status)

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

    def show_home(self):

        self.hide_screens()
        self.home_frame.pack(fill="both", expand=True)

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
            database_calls.add_book(*book)
            print(book)

        self.refresh_books()

