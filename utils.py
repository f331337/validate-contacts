def normalize_row(row: dict) -> dict:
    phone = row["phone"]
    dob = row["dob"]

    row.update(phone=normalize_phone(phone), dob=normalize_date(dob))
    return row


def normalize_phone(number: str) -> str:
    return number


def normalize_date(date: str) -> str:
    return date
