"""Fetch books from a REST API, store them in SQLite, and display them."""
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = "books.db"

def fetch_books(query="python", limit=20):
    params = {"q": query, "limit": limit, "fields": "key,title,author_name,first_publish_year"}
    response = requests.get(API_URL, params=params, timeout=15)
    response.raise_for_status()
    return [
        (d["key"], d.get("title", "Unknown"),
         ", ".join(d.get("author_name", [])) or "Unknown",
         d.get("first_publish_year"))
        for d in response.json().get("docs", [])
    ]

def save_books(conn, books):
    conn.execute("""CREATE TABLE IF NOT EXISTS books (
        id TEXT PRIMARY KEY, title TEXT NOT NULL, author TEXT, year INTEGER)""")
    with conn:  # one transaction; upsert makes re-runs safe
        conn.executemany("""INSERT INTO books VALUES (?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET title=excluded.title,
            author=excluded.author, year=excluded.year""", books)

def show_books(conn):
    for title, author, year in conn.execute(
            "SELECT title, author, year FROM books ORDER BY year"):
        print(f"{year or '----'} | {title} | {author}")

def main():
    try:
        books = fetch_books()
    except (requests.RequestException, ValueError) as exc:
        raise SystemExit(f"API request failed: {exc}")
    conn = sqlite3.connect(DB_PATH)
    try:
        save_books(conn, books)
        show_books(conn)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
