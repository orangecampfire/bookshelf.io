# bookshelf.io
An application for keeping track of books you have read in an easy to use, simple interface. 

## Current state:
- Create book entries that include author, title, and reading status.
- View entries in a table
- Delete selected entries

## Planned additions: 
- Add update function to modify existing entries
- Add confirmation before deletion
- Add additional columns such as "review" and "rating"
- Add import from CSV function to back up Goodreads and other book platform data

## Installation (Windows only)
Download the latest release and extract the ZIP file. Run the exe that is in the dist folder.

## Build from Source (Linux, MacOs)

- Download the latest release or each python file.

- Install [PyInstaller](https://pyinstaller.org/en/stable/usage.html), then run the following command in the same directory: 

`pyinstaller --onefile --windowed main.py`

This will make a single file build version for your specific OS without an I/O console
