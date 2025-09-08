from phonenumbers import (
    NumberParseException,
    parse,
    format_number,
    PhoneNumberFormat,
    is_valid_number,
)


def normalize_phone(number: str) -> str | None:
    if not number:
        return None

    number = clean_number(number)

    try:
        parsed = parse(number, None)
        if is_valid_number(parsed):
            return format_number(parsed, PhoneNumberFormat.E164)
    except NumberParseException:
        pass

    try:
        parsed = parse(number, "AE")
        if is_valid_number(parsed):
            return format_number(parsed, PhoneNumberFormat.E164)
    except NumberParseException:
        pass

    return None


def clean_number(number: str) -> str:
    if not number:
        return ""
    number = number.strip()
    number = number.replace("O", "0").replace("o", "0")

    cleaned = []
    for i, ch in enumerate(number):
        if ch.isdigit() or (ch == "+" and i == 0):
            cleaned.append(ch)
    return "".join(cleaned)
