from collections.abc import Generator
import csv

from services.normalizing_date import normalize_date
from services.normalizing_phone import normalize_phone


def normalize_row(row: dict) -> tuple[str | None, str | None]:
    phone = row["phone"]
    dob = row["dob"]
    normalized_phone, normalized_dob = normalize_phone(phone), normalize_date(dob)
    return normalized_phone, normalized_dob


def print_summary(proceeded: int, skipped_phone: int, skipped_date: int, valid: int):
    print(f"""Rows processed: {proceeded}
Skipped total: {skipped_phone + skipped_date}
Skipped by phone: {skipped_phone}
Skipped by date: {skipped_date}
Valid: {valid}""")


def read_csv(file_name: str) -> Generator[dict]:
    with open(file_name, "r", newline="") as csv_file:
        csv_reader = csv.DictReader(csv_file, delimiter=";")
        for row in csv_reader:
            yield row


def write_row_csv(file_name: str, row: dict):
    field_names = row.keys()
    with open(file_name, "a", newline="") as csv_file:
        csv_writer = csv.DictWriter(csv_file, field_names, delimiter=";")
        csv_writer.writerow(row)


def write_header(file_name, row):
    field_names = row.keys()
    with open(file_name, "a", newline="") as csv_file:
        csv_writer = csv.DictWriter(csv_file, field_names, delimiter=";")
        csv_writer.writeheader()
