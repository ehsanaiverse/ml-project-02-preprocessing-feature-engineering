# Data

## Source

- **Publisher:** U.S. EPA and U.S. DOE, FuelEconomy.gov
- **Download page:** https://www.fueleconomy.gov/feg/download.shtml
- **Direct file:** https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip
- **Column descriptions:** https://www.fueleconomy.gov/feg/ws/index.shtml
- **License:** public domain (U.S. government data). Please credit "U.S. EPA / U.S. DOE, FuelEconomy.gov".

## The version used in this project

All 15 portfolio projects use the **same file, downloaded on 28 Nov 2026**:

| Item | Value |
|---|---|
| Rows x columns | 50,744 x 84 |
| Model years | 1984-2027 (2027 is still incomplete) |
| ZIP size | 2.2 MB (about 22 MB unzipped) |
| SHA-256 of the ZIP | `5aedc6ba26b38ffbfa7c5995a3c686b51af7151b7becc63e350a4d94ca4e25b4` |

EPA updates the file when new vehicles are rated. `src/download_data.py` compares the downloaded file's SHA-256 "fingerprint" with the value above and tells you if the file has changed since 28 Nov 2026.

## Folders

| Folder | What is inside | Uploaded to GitHub? |
|---|---|---|
| `raw/` | the full ZIP file, downloaded by `python src/download_data.py` | No (too large to duplicate in 15 repositories) |
| `sample/vehicles_sample_500.csv` | 500 randomly chosen rows (all 84 columns, `random_state=42`) | Yes |

The same 500-row sample is included in all 15 repositories. You can use it to look at the data quickly or test the notebook (`USE_SAMPLE = True`).
