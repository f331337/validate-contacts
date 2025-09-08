from services.normalizing_phone import normalize_phone


def test_phone_number_ae_without_plus():
    number = "971542719583"
    assert normalize_phone(number) == "+971542719583"


def test_phone_number_ae_assume_local():
    number = "058_510_8603"
    assert normalize_phone(number) == "+971585108603"


def test_phone_number_international():
    number = "+1-415-555-2671"
    assert normalize_phone(number) == "+14155552671"


def test_phone_number_ae_assume_local_with_letter_o():
    number = "o522458591"
    assert normalize_phone(number) == "+971522458591"


def test_phone_number_international_without_leading_plus():
    number = "440207946o958"
    assert normalize_phone(number) is None  # TODO


def test_phone_number_ae_with_double_leading_zero():
    number = "009715851086O3"
    assert normalize_phone(number) == "+971585108603"


def test_phone_number_ae_assume_local_with_parentethes():
    number = "(056) 334 1057"
    assert normalize_phone(number) == "+971563341057"
