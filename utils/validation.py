from datetime import date

def validate_certificate_inputs(data):
    errors = []

    if not data.get("intern_name", "").strip():
        errors.append("Intern name cannot be empty.")

    if not data.get("position", "").strip():
        errors.append("Position cannot be empty.")

    if not data.get("department", "").strip():
        errors.append("Department cannot be empty.")

    if not data.get("signatory_name", "").strip():
        errors.append("Signatory name cannot be empty.")

    if not data.get("signatory_position", "").strip():
        errors.append("Signatory position cannot be empty.")

    start_date = data.get("start_date")
    end_date = data.get("end_date")
    issue_date = data.get("issue_date")

    if not start_date:
        errors.append("Start date cannot be empty.")

    if not end_date:
        errors.append("End date cannot be empty.")

    if not issue_date:
        errors.append("Issue date cannot be empty.")

    if start_date and end_date:
        if start_date > end_date:
            errors.append("Start date cannot be later than end date.")

    description = data.get("description", "")
    if len(description) > 500:
        errors.append("Description is too long. Please keep it under 500 characters.")

    return errors

def validate_recommendation_inputs(data):
    errors = []

    if not data.get("intern_name", "").strip():
        errors.append("Intern name cannot be empty.")

    if not data.get("position", "").strip():
        errors.append("Position cannot be empty.")

    if not data.get("responsibilities", "").strip():
        errors.append("Main responsibilities cannot be empty.")

    if not data.get("signatory_name", "").strip():
        errors.append("Signatory name cannot be empty.")

    if not data.get("signatory_position", "").strip():
        errors.append("Signatory position cannot be empty.")

    start_date = data.get("start_date")
    end_date = data.get("end_date")
    issue_date = data.get("issue_date")

    if not start_date:
        errors.append("Start date cannot be empty.")

    if not end_date:
        errors.append("End date cannot be empty.")

    if not issue_date:
        errors.append("Issue date cannot be empty.")

    if start_date and end_date:
        if start_date > end_date:
            errors.append("Start date cannot be later than end date.")

    return errors