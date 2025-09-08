from dateutil import parser


def normalize_date(date: str) -> str:
    try:
        dt = parser.parse(date, dayfirst=False, yearfirst=False)
        return dt.date().isoformat()
    except Exception:
        return None
