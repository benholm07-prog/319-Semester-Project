# Book Search Engine

A Python application that uses the Open Library API to let users search for books by title or author and view book details.

## Features

- Search for books by title or author.
- Display up to 10 search results.
- Select a book to view its description, first publication year, and ISBN when available.
- Return to the results or start a new search.
- Handle empty searches, invalid selections, and API connection errors.

## Project Files

- `app.py` — Contains the program, terminal menu, and API requests.
- `requirements.txt` — Lists the required Python package.
- `README.md` — Explains the project and how to run it.

## Requirements

- Python 3
- An internet connection to retrieve book information
- The `requests` Python package

## Installation

1. Download this repository using **Code → Download ZIP** on GitHub.
2. Extract the ZIP file.
3. Open a terminal in the extracted folder containing `app.py`.
4. Install the required package:

```bash
python -m pip install -r requirements.txt
```

On Windows, you can use `py` instead of `python`.

## Running the Program

From the folder containing `app.py`, run:

```bash
python app.py
```

On Windows:

```bash
py app.py
```

On macOS or Linux, use `python3` if `python` is unavailable.

The application runs in the terminal. No browser is needed.

## How to Use

1. Choose **1** to search by title or **2** to search by author.
2. Enter a title or author, such as `The Hobbit` or `J. R. R. Tolkien`.
3. Enter a result's number to view its details.
4. Press Enter to return to the results.
5. Enter **0** to start another search.
6. Choose **3** from the main menu to exit.

## How It Works

The program sends an HTTP GET request to Open Library's Search API and processes the JSON response. When a user selects a book, it requests additional information from the Works API.

## Limitations

- Book information depends on what Open Library provides.
- Missing information is displayed as unavailable.
- The publication year refers to the work's first publication, while the ISBN represents one available edition.
- This terminal version does not display cover images or save searches.
- Searches require an internet connection and an available API service.

## Author

Ben Holm  
COSC 319 — Software Engineering Concepts
