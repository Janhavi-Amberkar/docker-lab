"""Sales dashboard: Flask app (web container) + Redis visit counter (second container)."""
import csv
import os
from collections import defaultdict

from flask import Flask, jsonify

app = Flask(__name__)
DATA_FILE = os.environ.get("DATA_FILE", "data/sales.csv")
REDIS_HOST = os.environ.get("REDIS_HOST", "redis")

_memory_visits = 0  # used only if Redis is not available


def revenue_by_region():
    totals = defaultdict(int)
    with open(DATA_FILE, newline="") as f:
        for row in csv.DictReader(f):
            totals[row["region"]] += int(row["quantity"]) * int(row["price"])
    return dict(sorted(totals.items()))


def count_visit():
    """Count visits in Redis. The count survives container restarts because Redis uses a volume."""
    global _memory_visits
    try:
        import redis
        r = redis.Redis(host=REDIS_HOST, port=6379, socket_connect_timeout=2)
        return int(r.incr("visits")), "redis"
    except Exception:
        _memory_visits += 1
        return _memory_visits, "memory (Redis not reachable)"


@app.route("/")
def home():
    visits, store = count_visit()
    data = revenue_by_region()
    rows = "".join(f"<tr><td>{k}</td><td>Rs. {v:,}</td></tr>" for k, v in data.items())
    return f"""
    <html><body style="font-family:Arial;max-width:520px;margin:40px auto">
    <h2>Sales Dashboard (running in Docker)</h2>
    <table border="1" cellpadding="8" cellspacing="0">
      <tr><th>Region</th><th>Revenue</th></tr>{rows}
      <tr><td><b>Total</b></td><td><b>Rs. {sum(data.values()):,}</b></td></tr>
    </table>
    <p>Page visits: <b>{visits}</b> (stored in {store})</p>
    <p>API: <a href="/api/revenue">/api/revenue</a> | <a href="/health">/health</a></p>
    </body></html>
    """


@app.route("/api/revenue")
def api_revenue():
    return jsonify(revenue_by_region())


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
