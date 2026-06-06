import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from utils.file_helpers import ensure_folder_exists, get_unique_filepath, build_certificate_filename, format_date

def get_font_size_for_name(name):
    length = len(name)
    if length <= 20:
        return 32
    elif length <= 30:
        return 28
    elif length <= 40:
        return 24
    elif length <= 50:
        return 20
    else:
        return 17

def add_horizontal_line(paragraph):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), 'C0A96B')
    pBdr.append(bottom)
    pPr.append(pBdr)

def set_cell_background(cell, color_hex):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)

def generate_certificate(data, output_folder, date_format, logo_path=None):
    ensure_folder_exists(output_folder)

    intern_name = data["intern_name"].strip()
    company_name = data["company_name"].strip()
    position = data["position"].strip()
    department = data["department"].strip()
    project_name = data.get("project_name", "").strip()
    description = data.get("description", "").strip()
    start_date = format_date(data["start_date"], date_format)
    end_date = format_date(data["end_date"], date_format)
    issue_date_obj = data["issue_date"]
    issue_date = format_date(issue_date_obj, date_format)
    certificate_number = data.get("certificate_number", "").strip()
    signatory_name = data["signatory_name"].strip()
    signatory_position = data["signatory_position"].strip()

    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(29.7)
    section.page_height = Cm(21.0)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)

    if logo_path and os.path.exists(logo_path):
        logo_para = doc.add_paragraph()
        logo_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = logo_para.add_run()
        run.add_picture(logo_path, width=Inches(1.5))
    else:
        logo_para = doc.add_paragraph("[ Company Logo ]")
        logo_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        logo_run = logo_para.runs[0]
        logo_run.font.size = Pt(11)
        logo_run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    company_para = doc.add_paragraph(company_name)
    company_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    company_run = company_para.runs[0]
    company_run.font.size = Pt(14)
    company_run.font.bold = True
    company_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    doc.add_paragraph("")

    line_para = doc.add_paragraph("")
    add_horizontal_line(line_para)

    title_para = doc.add_paragraph("CERTIFICATE OF INTERNSHIP")
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title_para.runs[0]
    title_run.font.size = Pt(22)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(0xC0, 0xA9, 0x6B)

    presented_para = doc.add_paragraph("This is to certify that")
    presented_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    presented_run = presented_para.runs[0]
    presented_run.font.size = Pt(11)
    presented_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    name_para = doc.add_paragraph(intern_name)
    name_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_run = name_para.runs[0]
    name_run.font.size = Pt(get_font_size_for_name(intern_name))
    name_run.font.bold = True
    name_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    line_para2 = doc.add_paragraph("")
    add_horizontal_line(line_para2)

    body_text = (
        f"successfully completed an internship at {company_name} "
        f"from {start_date} to {end_date} "
        f"in the position of {position}.\n\n"
        f"During the internship, {intern_name} contributed to {description} "
        f"and demonstrated professionalism, responsibility, and a strong willingness to learn."
    )

    body_para = doc.add_paragraph(body_text)
    body_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    body_run = body_para.runs[0]
    body_run.font.size = Pt(11)
    body_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    if department or project_name:
        details_parts = []
        if department:
            details_parts.append(f"Department: {department}")
        if project_name:
            details_parts.append(f"Project: {project_name}")
        details_para = doc.add_paragraph("  |  ".join(details_parts))
        details_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        details_run = details_para.runs[0]
        details_run.font.size = Pt(10)
        details_run.font.italic = True
        details_run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_paragraph("")
    doc.add_paragraph("")

    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'

    left_cell = table.cell(0, 0)
    set_cell_background(left_cell, 'F7F3EC')
    left_cell.width = Cm(8)
    issue_para = left_cell.paragraphs[0]
    issue_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    issue_run = issue_para.add_run(f"Date of Issue\n{issue_date}")
    issue_run.font.size = Pt(10)
    issue_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    mid_cell = table.cell(0, 1)
    set_cell_background(mid_cell, 'FFFFFF')
    mid_cell.width = Cm(8)
    sig_para = mid_cell.paragraphs[0]
    sig_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sig_run = sig_para.add_run(f"\n\n________________________\n{signatory_name}\n{signatory_position}\n{company_name}")
    sig_run.font.size = Pt(10)
    sig_run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    right_cell = table.cell(0, 2)
    set_cell_background(right_cell, 'F7F3EC')
    right_cell.width = Cm(8)
    cert_para = right_cell.paragraphs[0]
    cert_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if certificate_number:
        cert_run = cert_para.add_run(f"Certificate No.\n{certificate_number}")
    else:
        cert_run = cert_para.add_run("Certificate No.\nN/A")
    cert_run.font.size = Pt(10)
    cert_run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    filename = build_certificate_filename(intern_name, issue_date_obj, ".docx")
    filepath = get_unique_filepath(output_folder, filename)
    doc.save(filepath)

    return filepath