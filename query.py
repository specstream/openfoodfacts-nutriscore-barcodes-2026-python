#!/usr/bin/env python3
"""Zero dependency Python CLI to stream and filter SpecStreamAI/openfoodfacts-nutriscore-barcodes-2026 from Hugging Face."""
import argparse
import csv
import io
import urllib.request

CSV_URL = "https://huggingface.co/datasets/SpecStreamAI/openfoodfacts-nutriscore-barcodes-2026/resolve/main/data.csv"


def main() -> None:
    parser = argparse.ArgumentParser(description="Query Open Food Facts NutriScore Barcodes 2026 Python CLI")
    parser.add_argument("--search", default="", help="Case insensitive substring filter across all columns")
    parser.add_argument("--limit", type=int, default=10, help="Maximum rows to print")
    args = parser.parse_args()

    req = urllib.request.Request(CSV_URL, headers={"User-Agent": "specstream-cli/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode("utf-8", errors="replace")

    reader = csv.DictReader(io.StringIO(text))
    needle = args.search.lower().strip()
    shown = 0
    for row in reader:
        if needle and not any(needle in str(v).lower() for v in row.values()):
            continue
        print(row)
        shown += 1
        if shown >= args.limit:
            break
    print(f"\nShown {shown} rows. Full live registry: https://specstream.ai/data/food-product")


if __name__ == "__main__":
    main()
