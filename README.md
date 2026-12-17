# AccuKnox Assignment 1: Python and Databases

Author: Soham Sontakke

## Contents

| File | Task |
| --- | --- |
| `q1_books.py` | Fetch books from a REST API, store them in SQLite and display them |
| `q2_scores.py` | Fetch student scores from an API, compute the average and draw a bar chart |
| `q3_csv_import.py` | Import users from a CSV file into SQLite |
| `users.csv` | Sample input for the CSV import |
| `requirements.txt` | Python dependencies |

## Setup

Requires Python 3.8 or later.

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### 1. Books: API to SQLite

```bash
python q1_books.py
```

Fetches up to 20 books matching "python" from the Open Library search API (internet required), saves them to `books.db` and prints them ordered by publication year. Re-running updates existing rows instead of duplicating them.

### 2. Student scores chart

```bash
python q2_scores.py              # built-in mock API with sample data
python q2_scores.py <API_URL>    # your own API
```

The API must return JSON like `[{"name": "Asha", "score": 82}]`. The script prints the average and saves the chart to `scores.png`.

### 3. CSV import

```bash
python q3_csv_import.py users.csv
```

The CSV needs `name` and `email` headers. Rows are saved to `users.db`. Rows with a missing name, an invalid email or a duplicate email (ignoring case) are skipped and reported.

With the sample file, the first run prints:

```
Inserted 2 users, skipped 2
  line 4: invalid data
  line 5: duplicate email
```

## Assumptions

- No specific APIs were given, so Open Library is used for books and a local mock API for scores.
- Email uniquely identifies a user.

## Design notes

- API calls use timeouts and check HTTP status.
- SQL values are passed as parameters to prevent SQL injection.
- Database writes run inside transactions.
