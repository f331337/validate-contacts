from services.normalizing_date import normalize_date


def test_date_dot_format():
    date = "02.01.1990"
    assert normalize_date(date) == "1990-02-01"


def test_date_dash_text_month():
    date = "Apr-05-2004"
    assert normalize_date(date) == "2004-04-05"


def test_date_dot_numeric():
    date = "5.22.1997"
    assert normalize_date(date) == "1997-05-22"


def test_date_slash_2digit_year():
    date = "09/09/01"
    assert normalize_date(date) == "2001-09-09"


def test_date_iso_format():
    date = "2003/07/01"
    assert normalize_date(date) == "2003-07-01"


def test_date_text_month():
    date = "22 Feb 2004"
    assert normalize_date(date) == "2004-02-22"


def test_date_dot_reversed():
    date = "1978.03.07"
    assert normalize_date(date) == "1978-03-07"


def test_date_dot_month_text():
    date = "07.Mar.1978"
    assert normalize_date(date) == "1978-03-07"


def test_date_hyphen_iso():
    date = "2001-09-09"
    assert normalize_date(date) == "2001-09-09"


def test_date_slash_short_year():
    date = "2/1/90"
    assert normalize_date(date) == "1990-02-01"


def test_date_full_text():
    date = "July 1, 2003"
    assert normalize_date(date) == "2003-07-01"


def test_date_slash_year_first():
    date = "2004/4/5"
    assert normalize_date(date) == "2004-04-05"


def test_date_dash_iso():
    date = "1990-01-02"
    assert normalize_date(date) == "1990-01-02"


def test_date_dash_short_year():
    date = "02-01-90"
    assert normalize_date(date) == "1990-02-01"


def test_date_dash_eu_format():
    date = "4-5-2004"
    assert normalize_date(date) == "2004-04-05"


def test_date_dash_alt():
    date = "02-01-1990"
    assert normalize_date(date) == "1990-02-01"


def test_date_dash_with_letter_in_phone():
    date = "04-5-2004"
    assert normalize_date(date) == "2004-04-05"


def test_date_iso_japan():
    date = "1985-07-20"
    assert normalize_date(date) == "1985-07-20"


def test_date_text_month_full():
    date = "22 Dec 1998"
    assert normalize_date(date) == "1998-12-22"


def test_date_month_year_text():
    date = "2004 Apr 5"
    assert normalize_date(date) == "2004-04-05"
