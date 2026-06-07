from datetime import date
from utils.file_helpers import sanitize_filename, format_date, build_certificate_filename


def test_sanitize_filename_removes_spaces():
    result = sanitize_filename("Jane Doe")
    assert result == "Jane_Doe"


def test_sanitize_filename_removes_special_characters():
    result = sanitize_filename("Jane/Doe:Test*File")
    assert result == "JaneDoeTestFile"


def test_sanitize_filename_strips_whitespace():
    result = sanitize_filename("  Jane Doe  ")
    assert result == "Jane_Doe"


def test_format_date_month_dd_yyyy():
    d = date(2026, 6, 5)
    result = format_date(d, "Month DD, YYYY")
    assert result == "June 05, 2026"


def test_format_date_dd_month_yyyy():
    d = date(2026, 6, 5)
    result = format_date(d, "DD Month YYYY")
    assert result == "05 June 2026"


def test_format_date_yyyy_mm_dd():
    d = date(2026, 6, 5)
    result = format_date(d, "YYYY-MM-DD")
    assert result == "2026-06-05"


def test_build_certificate_filename():
    result = build_certificate_filename("Jane Doe", date(2026, 6, 5), ".docx")
    assert result == "Certificate_Jane_Doe_2026-06-05.docx"