# 📞 CSV Normalizer

A CLI tool to normalize phone numbers and dates from a CSV file.

It reads a CSV file, standardizes the phone and date formats, writes valid entries to a new file, and optionally prints results and a summary.

---

## ⚙️ Installation (with [`uv`](https://github.com/astral-sh/uv))

```bash
uv sync
uv run main.py
```

## Usage 
```bash
uv run main.py -f sample.csv -o output.csv
```

## Example:
```bash
uv run main.py -f sample.csv -o "output.csv"

Rows processed: 50
Skipped total: 6
Skipped by phone: 4
Skipped by date: 2
Valid: 44
```

## Docker:
```bash
docker build -t csv-normalizer .
docker run --rm csv-normalizer
---
Rows processed: 50
Skipped total: 6
Skipped by phone: 4
Skipped by date: 2
Valid: 44
```
