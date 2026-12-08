import re
from functools import lru_cache

import requests
from flask import Flask, abort, render_template_string, request

app = Flask(__name__)

API_URL = "https://openlibrary.org"
HEADERS = {"User-Agent": "StudentBookSearch/1.0"}

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Book Search Engine</title>
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            background: #f3f5fa;
            color: #243047;
            font-family: Arial, sans-serif;
        }
        main {
            max-width: 1050px;
            margin: auto;
            padding: 45px 20px;
        }
        h1 { margin-bottom: 8px; }
        .subtitle { color: #596579; margin-bottom: 28px; }
        form {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 25px;
        }
        input, select, button {
            padding: 13px;
            border: 1px solid #cbd2df;
            border-radius: 8px;
            font-size: 16px;
        }
        input { flex: 1; min-width: 180px; }
        button, .button {
            background: #354ed5;
            color: white;
            border: none;
            cursor: pointer;
            text-decoration: none;
        }
        .button {
            display: inline-block;
            padding: 11px 16px;
            border-radius: 8px;
        }
        button:hover, .button:hover { background: #263ba9; }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
        }
        .card, .details {
            background: white;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 3px 12px #0000000d;
        }
        .cover {
            width: 130px;
            height: 190px;
            object-fit: contain;
            display: block;
            margin: 0 auto 18px;
        }
        .placeholder {
            background: #e8ecf5;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            color: #596579;
        }
        .card h2 { font-size: 19px; }
        .card p { color: #596579; }
        .message {
            padding: 16px;
            background: #fff0d4;
            border-radius: 8px;
            margin-bottom: 20px;
        }
        .details { margin-top: 22px; }
        .description { white-space: pre-wrap; line-height: 1.7; }
        footer { margin-top: 35px; color: #596579; font-size: 14px; }
    </style>
</head>
<body>
<main>
    <h1>Book Search Engine</h1>
    <p class="subtitle">Find your next read by title or author.</p>

    {% if detail %}
        <a class="button"
           href="{{ url_for('index', q=query, search_type=search_type) }}">
            Back to results
        </a>

        <section class="details">
            {% if detail.cover %}
                <img class="cover" src="{{ detail.cover }}"
                     alt="Cover of {{ detail.title }}">
            {% else %}
                <div class="cover placeholder">No cover available</div>
            {% endif %}

            <h2>{{ detail.title }}</h2>
            <p><strong>Author:</strong> {{ detail.author }}</p>
            <p><strong>First published:</strong> {{ detail.year }}</p>
            <p><strong>ISBN (one available edition):</strong>
                {{ detail.isbn }}
            </p>
            <h3>Description</h3>
            <p class="description">{{ detail.description }}</p>
        </section>
    {% else %}
        <form method="get" action="{{ url_for('index') }}">
            <label for="search-type">Search by</label>
            <select id="search-type" name="search_type">
                <option value="title"
                    {% if search_type == 'title' %}selected{% endif %}>
                    Title
                </option>
                <option value="author"
                    {% if search_type == 'author' %}selected{% endif %}>
                    Author
                </option>
            </select>

            <input type="search" name="q" value="{{ query }}"
                   placeholder="Enter a book title or an author"
                   aria-label="Book title or an author"
                   maxlength="200" required>
            <button type="submit">Search</button>
        </form>

        {% if message %}
            <p class="message" role="status">{{ message }}</p>
        {% endif %}

        {% if books %}
            <p>Showing up to 24 results for “{{ query }}”.</p>
            <div class="grid">
                {% for book in books %}
                    <article class="card">
                        {% if book.cover %}
                            <img class="cover" src="{{ book.cover }}"
                                 alt="Cover of {{ book.title }}"
                                 loading="lazy">
                        {% else %}
                            <div class="cover placeholder">
                                No cover available
                            </div>
                        {% endif %}

                        <h2>{{ book.title }}</h2>
                        <p>{{ book.author }}</p>
                        <p>First published: {{ book.year }}</p>

                        <a class="button"
                           href="{{ url_for('book_details',
                                            work_id=book.id,
                                            q=query,
                                            search_type=search_type) }}">
                            View details
                        </a>
                    </article>
                {% endfor %}
            </div>
        {% endif %}
    {% endif %}

    <footer>Book information provided by Open Library.</footer>
</main>
</body>
</html>
"""


def get_json(path, params=None):
    response = requests.get(
        API_URL + path,
        params=params,
        headers=HEADERS,
        timeout=15,
    )
    response.raise_for_status()
    return response.json()


def normalize_book(document):
    work_id = document.get("key", "").split("/")[-1]

    if not re.fullmatch(r"OL[0-9]+W", work_id):
        return None

    cover_id = document.get("cover_i")
    isbns = document.get("isbn") or []

    return {
        "id": work_id,
        "title": document.get("title") or "Unknown title",
        "author": ", ".join(document.get("author_name") or [])
        or "Unknown author",
        "year": document.get("first_publish_year") or "Not available",
        "isbn": next(
            (isbn for isbn in isbns if len(isbn) == 13),
            isbns[0] if isbns else "Not available",
        ),
        "cover": (
            f"https://covers.openlibrary.org/b/id/{cover_id}-M.jpg"
            if cover_id else None
        ),
    }


@lru_cache(maxsize=64)
def search_books(query, search_type):
    data = get_json(
        "/search.json",
        {
            search_type: query,
            "limit": 24,
            "fields": (
                "key,title,author_name,first_publish_year,cover_i,isbn"
            ),
        },
    )

    books = []
    for document in data.get("docs", []):
        book = normalize_book(document)
        if book:
            books.append(book)

    return books


def search_inputs():
    query = request.args.get("q", "").strip()[:200]
    search_type = request.args.get("search_type", "title")

    if search_type not in ("title", "author"):
        search_type = "title"

    return query, search_type


@app.route("/")
def index():
    query, search_type = search_inputs()
    books = []
    message = None

    if query:
        try:
            books = search_books(query, search_type)
            if not books:
                message = "No books found. Try another title or author."
        except (requests.RequestException, ValueError):
            message = (
                "The book service is unavailable right now. "
                "Please try again later."
            )
    elif "q" in request.args:
        message = "Please enter a title or author."

    return render_template_string(
        PAGE,
        query=query,
        search_type=search_type,
        books=books,
        message=message,
        detail=None,
    )


@app.route("/book/<work_id>")
def book_details(work_id):
    if not re.fullmatch(r"OL[0-9]+W", work_id):
        abort(404)

    query, search_type = search_inputs()

    try:
        # Reuse search information when the book came from the results.
        books = search_books(query, search_type) if query else []
        book = next(
            (dict(item) for item in books if item["id"] == work_id),
            None,
        )

        work = get_json(f"/works/{work_id}.json")

        # Also support opening a book's details link directly.
        if book is None:
            book = {
                "id": work_id,
                "title": work.get("title") or "Unknown title",
                "author": "Not available",
                "year": work.get("first_publish_date")
                or "Not available",
                "isbn": "Not available",
                "cover": None,
            }

        description = work.get("description")
        if isinstance(description, dict):
            description = description.get("value")

        book["description"] = (
            description if isinstance(description, str) and description
            else "No description available."
        )

        covers = work.get("covers") or []
        cover_id = next(
            (value for value in covers
             if isinstance(value, int) and value > 0),
            None,
        )
        if not book["cover"] and cover_id:
            book["cover"] = (
                f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg"
            )

        return render_template_string(
            PAGE,
            query=query,
            search_type=search_type,
            books=[],
            message=None,
            detail=book,
        )

    except (requests.RequestException, ValueError):
        return render_template_string(
            PAGE,
            query=query,
            search_type=search_type,
            books=[],
            message="Unable to load book details. Please try again later.",
            detail=None,
        ), 503


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)