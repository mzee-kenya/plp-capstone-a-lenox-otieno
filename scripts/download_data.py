"""Download the official UCI Online Retail II workbook."""
from pathlib import Path
from urllib.request import urlopen, Request
from zipfile import ZipFile
import io

URL = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
DEST = Path(__file__).resolve().parents[1] / "data" / "raw" / "online_retail_II.xlsx"

def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    if DEST.exists() and DEST.stat().st_size > 1_000_000:
        print(f"Workbook already exists: {DEST}")
        return
    request = Request(URL, headers={"User-Agent": "RetailPulse educational analytics project"})
    print("Downloading official UCI Online Retail II archive...")
    with urlopen(request, timeout=180) as response:
        payload = response.read()
    with ZipFile(io.BytesIO(payload)) as archive:
        matches = [n for n in archive.namelist() if n.lower().endswith(".xlsx")]
        if not matches:
            raise RuntimeError("No .xlsx workbook found in UCI archive.")
        DEST.write_bytes(archive.read(matches[0]))
    print(f"Saved {DEST} ({DEST.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
