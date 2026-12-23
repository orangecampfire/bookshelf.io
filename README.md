# bookshelf.io
An application for keeping track of books you have read in an easy to use, simple interface. 
Built with Python, SQLite, and CustomTkinter.

## Current features (v1.0.3):
- Create custom book entries that include author, title, and reading status.
- Import Goodreads CSV book data into local database
- View entries in a table
- Delete selected entries
- Confirmation before deletion
- Update function to modify existing entries
- Sort by column
- See all Goodreads data by hitting details button

## Planned additions: 
- Export to CSV

## Installation (Windows)
1. Download the latest release.
2. Extract the ZIP file.
3. Run `Bookshelf.exe`.

## Build from Source (Linux, MacOs)
- Clone the repository or download the source code
- Install [PyInstaller](https://pyinstaller.org/en/stable/usage.html)
- Run the following command in the same directory: 
`pyinstaller --onefile --windowed main.py`

This will make a single file build version for your specific OS without an I/O console. The executable will be in the folder "dist", more information can be found in the PyInstaller documentation (linked above).

### One Last Note 
Bookshelf.io currently supports importing all Goodreads fields into the database. The main library view displays only essential information, while additional metadata can be viewed through the Details popup.


## Feedback
If you have any suggestions or frustrations, please, let me know so I can make the app better.
