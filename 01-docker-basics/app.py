"""Docker basics: a tiny Python program that reads sales.csv and prints revenue by region."""
import csv
import os
from collections import defaultdict

DATA_FILE = os.environ.get("DATA_FILE", "data/sales.csv")

revenue = defaultdict(int)
with open(DATA_FILE, newline="") as f:
    for row in csv.DictReader(f):
        revenue[row["region"]] += int(row["quantity"]) * int(row["price"])

print("Running inside a Docker container")
print("Data file:", DATA_FILE)
print("-" * 30)
for region in sorted(revenue):
    print(f"{region:<12} Rs. {revenue[region]}")
print("-" * 30)
print("Total        Rs.", sum(revenue.values()))
