#!/usr/bin/env python3
"""Download the image files referenced by the Caveman Coffee Shop HTML."""
import csv
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
PHOTO_DIR = ROOT / "photos"
PHOTO_DIR.mkdir(exist_ok=True)

with (ROOT / "image_sources.csv").open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        filename, url = row["filename"], row["source_url"]
        destination = PHOTO_DIR / filename
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                data = response.read()
            destination.write_bytes(data)
            print(f"Downloaded: {destination.name} ({len(data)} bytes)")
        except Exception as exc:
            print(f"FAILED: {filename}: {exc}")

print(f"\nFinished. Check the photos folder: {PHOTO_DIR}")
