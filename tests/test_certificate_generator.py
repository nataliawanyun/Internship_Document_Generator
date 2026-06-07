import os
import pytest
from datetime import date
from utils.certificate_generator import generate_certificate
from utils.pptx_certificate_generator import generate_pptx_certificate

TEST_OUTPUT = "generated_documents/test_output"


def make_test_data():
    return {
        "intern_name": "Jane Doe",
        "company_name": "Test Company",
        "position": "Software Engineer Intern",
        "department": "Engineering",
        "project_name": "Test Project",
        "description": "developing new features",
        "start_date": date(2026, 1, 1),
        "end_date": date(2026, 6, 1),
        "issue_date": date(2026, 6, 5),
        "certificate_number": "CERT-001",
        "signatory_name": "John Smith",
        "signatory_position": "HR Manager",
    }


def test_generate_word_certificate_creates_file():
    data = make_test_data()
    filepath = generate_certificate(
        data=data,
        output_folder=TEST_OUTPUT,
        date_format="Month DD, YYYY",
        logo_path=None
    )
    assert os.path.exists(filepath)
    assert filepath.endswith(".docx")


def test_generate_pptx_certificate_creates_file():
    data = make_test_data()
    filepath = generate_pptx_certificate(
        data=data,
        output_folder=TEST_OUTPUT,
        date_format="Month DD, YYYY",
        logo_path=None,
        month_year_only=False
    )
    assert os.path.exists(filepath)
    assert filepath.endswith(".pptx")


def test_generate_certificate_with_long_name():
    data = make_test_data()
    data["intern_name"] = "Alexandrina Konstantinopoulos-Papadopoulos"
    filepath = generate_certificate(
        data=data,
        output_folder=TEST_OUTPUT,
        date_format="Month DD, YYYY",
        logo_path=None
    )
    assert os.path.exists(filepath)


def test_generate_certificate_month_year_only():
    data = make_test_data()
    filepath = generate_pptx_certificate(
        data=data,
        output_folder=TEST_OUTPUT,
        date_format="Month DD, YYYY",
        logo_path=None,
        month_year_only=True
    )
    assert os.path.exists(filepath)