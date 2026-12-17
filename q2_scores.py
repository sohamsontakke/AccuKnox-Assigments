"""Fetch student scores from an API, compute the average, and draw a bar chart.
Usage: python q2_scores.py [API_URL]
With no URL, a built-in local mock API with sample data is used."""
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import requests

SAMPLE = [{"name": n, "score": s} for n, s in
          [("Asha", 82), ("Ravi", 67), ("Meera", 91), ("John", 74), ("Sara", 88)]]

class MockAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(SAMPLE).encode())

    def log_message(self, *args):
        pass

def start_mock():
    server = HTTPServer(("127.0.0.1", 0), MockAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}/scores"

def fetch_scores(url):
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    records = [r for r in response.json() if isinstance(r.get("score"), (int, float))]
    if not records:
        raise ValueError("no valid scores returned")
    return records

def plot(records, average, path="scores.png"):
    plt.figure(figsize=(8, 5))
    bars = plt.bar([r["name"] for r in records], [r["score"] for r in records])
    plt.bar_label(bars)
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.1f}")
    plt.title("Student Test Scores")
    plt.ylabel("Score")
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=150)

def main():
    url = sys.argv[1] if len(sys.argv) > 1 else start_mock()
    records = fetch_scores(url)
    average = mean(r["score"] for r in records)
    print(f"Average score: {average:.2f}")
    plot(records, average)
    print("Chart saved to scores.png")

if __name__ == "__main__":
    main()
