# Online Library

Simple Python project for my Advanced Programming course.

## What it does

- Flask backend (backend.py) provides HTTP endpoints to list, search, create, and delete media items (books, films, magazines).
- Tkinter GUI (Gui.py) calls the backend to show all media, filter by category, search by exact name, add new items, and delete selected ones.
- Data is stored persistently in media.json using helper functions in Storage.py.

## How to run

1. Install Python 3 and Git.
2. Clone the repo: https://github.com/VinuSre/Online-Library.git
3. Install dependencies:pip install flask requests
4. Start the backend (first terminal):python backend.py
5. In a second terminal, start the GUI:python Gui.py
6. Use the GUI window to add, list, search, and delete media items.
