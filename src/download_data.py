"""Download the EPA fuel economy dataset into data/raw/.

Run from the repository root:
    python src/download_data.py
"""
import hashlib
import pathlib
import urllib.request

URL = "https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip"
SAVE_PATH = pathlib.Path("data/raw/vehicles_2026-11-28.csv.zip")

# SHA-256 "fingerprint" of the exact file used in this project (downloaded 28 Nov 2026).
# If even one byte of the file changes, the fingerprint changes.
EXPECTED_SHA256 = "5aedc6ba26b38ffbfa7c5995a3c686b51af7151b7becc63e350a4d94ca4e25b4"

SAVE_PATH.parent.mkdir(parents=True, exist_ok=True)

print("Downloading", URL)
request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
data = urllib.request.urlopen(request, timeout=120).read()
SAVE_PATH.write_bytes(data)
print(f"Saved {len(data):,} bytes to {SAVE_PATH}")

if hashlib.sha256(data).hexdigest() == EXPECTED_SHA256:
    print("Check passed: this is exactly the same file used in the project.")
else:
    print("Note: EPA has updated the file since 28 Nov 2026.")
    print("The notebook will still run, but some numbers may differ slightly from the README.")
