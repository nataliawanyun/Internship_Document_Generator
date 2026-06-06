import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from utils.file_helpers import ensure_folder_exists, get_unique_filepath, format_date

def add_horizontal_line(paragraph, color='1A1A2E'):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)

def build_recommendation_filename(intern_name, issue_date, ext):
    from utils.file_helpers import sanitize_filename
    safe_name = sanitize_filename(intern_name)
    date_str = issue_date.strftime("%Y-%m-%d")
    return f"Recommendation_{safe_name}_{date_str}{ext}"

def generate_recommendation(data, output_folder, date_format, logo_path=None):
    ensure_folder_exists(output_folder)

    intern_name = data["intern_name"].strip()
    company_name = data["company_name"].strip()
    company_address = data.get("company_address", "").strip()
    company_website = data.get("company_website", "").strip()
    company_email = data.get("company_email", "").strip()
    company_phone = data.get("company_phone", "").strip()
    position = data["position"].strip()
    department = data.get("department", "").strip()
    project_name = data.get("project_name", "").strip()
    responsibilities = data.get("responsibilities", "").strip()
    skills = data.get("skills", "").strip()
    strengths = data.get("strengths", "").strip()
    achievements = data.get("achievements", "").strip()
    performance_comments = data.get("performance_comments", "").strip()
    recommendation_statement = data.get("recommendation_statement", "").strip()
    start_date = format_date(data["start_date"], date_format)
    end_date = format_date(data["end_date"], date_format)
    issue_date_obj = data["issue_date"]
    issue_date = format_date(issue_date_obj, date_format)
    signatory_name = data["signatory_name"].strip()
    signatory_position = data["signatory_position"].strip()

    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)

    # Logo
    if logo_path and os.path.exists(logo_path):
        logo_para = doc.add_paragraph()
        logo_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = logo_para.add_run()
        run.add_picture(logo_path, width=Inches(1.2))
    else:
        logo_para = doc.add_paragraph("[ Company Logo ]")
        logo_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        logo_run = logo_para.runs[0]
        logo_run.font.size = Pt(10)
        logo_run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    # Company name
    company_para = doc.add_paragraph(company_name)
    company_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    company_run = company_para.runs[0]
    company_run.font.size = Pt(16)
    company_run.font.bold = True
    company_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    # Company details
    details = []
    if company_address:
        details.append(company_address)
    if company_website:
        details.append(company_website)
    if company_email:
        details.append(company_email)
    if company_phone:
        details.append(company_phone)

    if details:
        details_para = doc.add_paragraph(" | ".join(details))
        details_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        details_run = details_para.runs[0]
        details_run.font.size = Pt(9)
        details_run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # Divider line
    line_para = doc.add_paragraph("")
    add_horizontal_line(line_para)

    doc.add_paragraph("")

    # Date
    date_para = doc.add_paragraph(issue_date)
    date_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    date_run = date_para.runs[0]
    date_run.font.size = Pt(11)
    date_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    doc.add_paragraph("")

    # Subject line
    subject_para = doc.add_paragraph()
    subject_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    subject_run = subject_para.add_run(f"Subject: Letter of Recommendation for {intern_name}")
    subject_run.font.size = Pt(11)
    subject_run.font.bold = True
    subject_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    doc.add_paragraph("")

    # Salutation
    sal_para = doc.add_paragraph("To Whom It May Concern,")
    sal_run = sal_para.runs[0]
    sal_run.font.size = Pt(11)
    sal_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    doc.add_paragraph("")

    # Paragraph 1 - Introduction
    intro_text = (
        f"I am pleased to recommend {intern_name}, who completed an internship at "
        f"{company_name} from {start_date} to {end_date} in the position of {position}"
    )
    if department:
        intro_text += f", under the {department} department"
    if project_name:
        intro_text += f", working on the {project_name} project"
    intro_text += "."

    intro_para = doc.add_paragraph(intro_text)
    intro_run = intro_para.runs[0]
    intro_run.font.size = Pt(11)
    intro_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    doc.add_paragraph("")

    # Paragraph 2 - Responsibilities and Skills
    body_text = f"During the internship, {intern_name} was responsible for {responsibilities}."
    if skills:
        body_text += f" {intern_name} demonstrated strong skills in {skills}"
    if strengths:
        body_text += f" and consistently showed {strengths}."
    else:
        body_text += "."

    body_para = doc.add_paragraph(body_text)
    body_run = body_para.runs[0]
    body_run.font.size = Pt(11)
    body_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    doc.add_paragraph("")

    # Paragraph 3 - Achievements
    if achievements:
        ach_text = f"Notable contributions included {achievements}."
        if performance_comments:
            ach_text += f" {performance_comments}"
        ach_para = doc.add_paragraph(ach_text)
        ach_run = ach_para.runs[0]
        ach_run.font.size = Pt(11)
        ach_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
        doc.add_paragraph("")

    # Final recommendation
    if recommendation_statement:
        rec_para = doc.add_paragraph(recommendation_statement)
    else:
        rec_para = doc.add_paragraph(
            f"Based on the performance demonstrated during the internship, I am pleased to "
            f"recommend {intern_name} for future academic and professional opportunities."
        )
    rec_run = rec_para.runs[0]
    rec_run.font.size = Pt(11)
    rec_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    doc.add_paragraph("")
    doc.add_paragraph("")

    # Closing
    closing_para = doc.add_paragraph("Sincerely,")
    closing_run = closing_para.runs[0]
    closing_run.font.size = Pt(11)
    closing_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    # Signature space
    doc.add_paragraph("")
    doc.add_paragraph("")
    doc.add_paragraph("")

    # Signatory line
    line_para2 = doc.add_paragraph("________________________")
    line_run = line_para2.runs[0]
    line_run.font.size = Pt(11)
    line_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    sig_name_para = doc.add_paragraph(signatory_name)
    sig_name_run = sig_name_para.runs[0]
    sig_name_run.font.size = Pt(11)
    sig_name_run.font.bold = True
    sig_name_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    sig_pos_para = doc.add_paragraph(signatory_position)
    sig_pos_run = sig_pos_para.runs[0]
    sig_pos_run.font.size = Pt(11)
    sig_pos_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    sig_company_para = doc.add_paragraph(company_name)
    sig_company_run = sig_company_para.runs[0]
    sig_company_run.font.size = Pt(11)
    sig_company_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    # Save
    filename = build_recommendation_filename(intern_name, issue_date_obj, ".docx")
    filepath = get_unique_filepath(output_folder, filename)
    doc.save(filepath)

    return filepath