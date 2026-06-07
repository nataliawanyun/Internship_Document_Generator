from datetime import date
from utils.validation import validate_certificate_inputs, validate_recommendation_inputs


def make_valid_cert_data():
    return {
        "intern_name": "Jane Doe",
        "company_name": "Test Company",
        "position": "Software Engineer Intern",
        "department": "Engineering",
        "description": "developing new features",
        "start_date": date(2026, 1, 1),
        "end_date": date(2026, 6, 1),
        "issue_date": date(2026, 6, 5),
        "signatory_name": "John Smith",
        "signatory_position": "HR Manager",
    }


def make_valid_rec_data():
    return {
        "intern_name": "Jane Doe",
        "company_name": "Test Company",
        "position": "Software Engineer Intern",
        "responsibilities": "developing REST APIs",
        "start_date": date(2026, 1, 1),
        "end_date": date(2026, 6, 1),
        "issue_date": date(2026, 6, 5),
        "signatory_name": "John Smith",
        "signatory_position": "HR Manager",
    }


def test_valid_certificate_has_no_errors():
    data = make_valid_cert_data()
    errors = validate_certificate_inputs(data)
    assert errors == []


def test_certificate_empty_intern_name():
    data = make_valid_cert_data()
    data["intern_name"] = ""
    errors = validate_certificate_inputs(data)
    assert any("Intern name" in e for e in errors)


def test_certificate_empty_position():
    data = make_valid_cert_data()
    data["position"] = ""
    errors = validate_certificate_inputs(data)
    assert any("Position" in e for e in errors)


def test_certificate_start_date_after_end_date():
    data = make_valid_cert_data()
    data["start_date"] = date(2026, 6, 1)
    data["end_date"] = date(2026, 1, 1)
    errors = validate_certificate_inputs(data)
    assert any("Start date" in e for e in errors)


def test_certificate_description_too_long():
    data = make_valid_cert_data()
    data["description"] = "x" * 501
    errors = validate_certificate_inputs(data)
    assert any("too long" in e for e in errors)


def test_valid_recommendation_has_no_errors():
    data = make_valid_rec_data()
    errors = validate_recommendation_inputs(data)
    assert errors == []


def test_recommendation_empty_intern_name():
    data = make_valid_rec_data()
    data["intern_name"] = ""
    errors = validate_recommendation_inputs(data)
    assert any("Intern name" in e for e in errors)


def test_recommendation_empty_responsibilities():
    data = make_valid_rec_data()
    data["responsibilities"] = ""
    errors = validate_recommendation_inputs(data)
    assert any("responsibilities" in e for e in errors)