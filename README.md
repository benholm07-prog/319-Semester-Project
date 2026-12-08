# Book Search Engine

A Python web application that uses the Open Library API to let users search for books by title or author and view book details.

## Features

- Search for books by title or author.
- Display up to 24 matching books.
- Show book titles, authors, cover images, and first publication years.
- Select a book to view its description and ISBN when available.
- Return to search results after viewing a book.
- Display messages for empty searches, missing information, and API connection errors.

## Project Files

- `app.py` — Contains the Flask application, page layout, and API requests.
- `requirements.txt` — Lists the Python packages needed to run the application.
- `README.md` — Explains the project and how to run it.

## Requirements

- Python 3
- An internet connection
- A web browser
- Flask and requests, installed using the instructions below

## Installation

1. On the GitHub repository page, click **Code → Download ZIP**.
2. Extract the downloaded ZIP file.
3. Open a terminal in the extracted folder containing `app.py`.
4. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

On Windows, you can use:

```bash
py -m pip install -r requirements.txt
```

On macOS or Linux, use `python3` if `python` is unavailable.

The `requirements.txt` file should contain:

```text
Flask
requests
```

## Running the Application

From the folder containing `app.py`, run:

```bash
python app.py
```

On Windows:

```bash
py app.py
```

On macOS or Linux:

```bash
python3 app.py
```

Once the terminal shows that the server is running, open this address in your browser:

http://127.0.0.1:5000

Keep the terminal open while using the application. To stop the server, press **Ctrl + C** in the terminal.

## How to Use

1. Select **Title** or **Author** from the dropdown.
2. Enter a book title or author, such as `The Hobbit` or `J. R. R. Tolkien`.
3. Click **Search** to display matching books.
4. Click **View details** under a book to see additional information.
5. Click **Back to results** to return to the search results.
6. Enter another search whenever you want to find different books.

## How It Works

Flask runs the application locally and displays the pages in a browser. The Python code sends HTTP GET requests to Open Library's Search API and processes the returned JSON data. When a user selects a book, the application requests its description from the Works API.

HTML and CSS are included inside `app.py` to create and style the pages. Recent search results are temporarily cached in memory to reduce repeated API requests.

## Limitations

- An internet connection is required to retrieve book information and cover images.
- Some books may not have a description, cover image, publication year, or ISBN.
- The publication year refers to the work's first publication. The ISBN represents one available edition.
- Each search displays a maximum of 24 results.
- The application does not permanently save searches or provide user accounts.
- Searches may fail if Open Library is unavailable.

## Troubleshooting

### Python cannot find app.py

Make sure the terminal is open in the folder containing `app.py`.

### A package is missing

Run the installation command again:

```bash
python -m pip install -r requirements.txt
```

Use `py` on Windows or `python3` on macOS or Linux if needed.

### The browser cannot connect

Make sure `app.py` is still running in the terminal, then open:

http://127.0.0.1:5000

### No results or an API error appears

Check your internet connection and try another search. If the book service is unavailable, try again later.

## Author

Ben Holm  
COSC 319 — Software Engineering Concepts
