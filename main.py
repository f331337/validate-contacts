import csv
from typing import Generator

from utils import normalize_row


def main(file_name: str = "sample.csv"):
    rows = read_csv(file_name)
    skipped = 0
    for row in rows:
        row = normalize_row(row)
        if not row:
            skipped += 1
            continue
        write_csv("output.csv", row)


def read_csv(file_name: str) -> Generator[dict]:
    with open(file_name, "r", newline="") as csv_file:
        csv_reader = csv.DictReader(csv_file, delimiter=";")
        for row in csv_reader:
            yield row


def write_csv(file_name: str, row: dict):
    field_names = row.keys()
    with open(file_name, "a", newline="") as csv_file:
        csv_writer = csv.DictWriter(csv_file, field_names)
        print(row)
        csv_writer.writerow(row)


if __name__ == "__main__":
    main()
