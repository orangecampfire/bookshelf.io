# bookshelf.io
An application for keeping track of books you have read in an easy to use, simple interface. 
Built with Python, SQLite, and CustomTkinter.

## Current features (v1.0.2):
- Create book entries that include author, title, and reading status.
- View entries in a table
- Delete selected entries
- Confirmation before deletion
- Import from CSV function to back up Goodreads and other book platform data (only author, title, and reading status for now)
- Update function to modify existing entries
- Sort by column


## Planned additions: 
- Export to CSV
- Add all additional columns found in Goodreads CSV data to the database
- Details popup

## Installation (Windows only)
Download the latest release and extract the ZIP file. Run the executable. 

## Build from Source (Linux, MacOs)

- Clone the repository or download the source code

- Install [PyInstaller](https://pyinstaller.org/en/stable/usage.html), then run the following command in the same directory: 

`pyinstaller --onefile --windowed main.py`

This will make a single file build version for your specific OS without an I/O console


## Feedback
If you have any suggestions or frustrations, please, let me know so I can make the app better.
