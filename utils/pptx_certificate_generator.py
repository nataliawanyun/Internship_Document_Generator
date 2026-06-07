import os
from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from utils.file_helpers import ensure_folder_exists, get_unique_filepath, format_date, sanitize_filename


def get_font_size_for_name(name):
    length = len(name)
    if length <= 15:
        return 44
    elif length <= 20:
        return 38
    elif length <= 30:
        return 32
    elif length <= 40:
        return 26
    elif length <= 50:
        return 22
    else:
        return 18


def add_textbox(slide, text, left, top, width, height,
                font_size=12, bold=False, italic=False,
                color=None, align=PP_ALIGN.CENTER, wrap=True):
    if color is None:
        color = RGBColor(0x1A, 0x1A, 0x2E)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox


def add_rectangle(slide, left, top, width, height,
                  fill_color=None, line_color=None, line_width=None):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        if line_width:
            shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def format_issue_date(date_obj, date_format, month_year_only=False):
    if month_year_only:
        return date_obj.strftime("%B %Y")
    return format_date(date_obj, date_format)


def generate_pptx_certificate(data, output_folder, date_format,
                               logo_path=None, month_year_only=False):
    ensure_folder_exists(output_folder)

    intern_name        = data["intern_name"].strip()
    company_name       = data["company_name"].strip()
    position           = data["position"].strip()
    department         = data.get("department", "").strip()
    project_name       = data.get("project_name", "").strip()
    description        = data.get("description", "").strip()
    start_date         = format_date(data["start_date"], date_format)
    end_date           = format_date(data["end_date"], date_format)
    issue_date_obj     = data["issue_date"]
    issue_date         = format_issue_date(issue_date_obj, date_format, month_year_only)
    certificate_number = data.get("certificate_number", "").strip()
    signatory_name     = data["signatory_name"].strip()
    signatory_position = data["signatory_position"].strip()

    prs = Presentation()
    prs.slide_width  = Cm(29.7)
    prs.slide_height = Cm(21.0)

    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    W = prs.slide_width
    H = prs.slide_height

    DARK_NAVY  = RGBColor(0x1A, 0x1A, 0x2E)
    GOLD       = RGBColor(0xC0, 0xA9, 0x6B)
    LIGHT_GOLD = RGBColor(0xF7, 0xF3, 0xEC)
    MID_GRAY   = RGBColor(0x44, 0x44, 0x44)
    WHITE      = RGBColor(0xFF, 0xFF, 0xFF)

    add_rectangle(slide, 0, 0, W, H, fill_color=WHITE)

    m = Cm(0.5)
    add_rectangle(slide, m, m, W - 2*m, H - 2*m,
                  line_color=GOLD, line_width=Pt(3))

    m2 = Cm(0.8)
    add_rectangle(slide, m2, m2, W - 2*m2, H - 2*m2,
                  line_color=GOLD, line_width=Pt(1))

    add_rectangle(slide, 0, 0, W, Cm(3.2), fill_color=DARK_NAVY)
    add_rectangle(slide, 0, H - Cm(2.8), W, Cm(2.8), fill_color=DARK_NAVY)

    if logo_path and os.path.exists(logo_path):
        try:
            wm_w = Cm(10)
            wm_h = Cm(10)
            wm_l = (W - wm_w) / 2
            wm_t = (H - wm_h) / 2
            pic  = slide.shapes.add_picture(logo_path, wm_l, wm_t, wm_w, wm_h)
            slide.shapes._spTree.remove(pic._element)
            slide.shapes._spTree.insert(2, pic._element)
        except Exception:
            pass

    if logo_path and os.path.exists(logo_path):
        try:
            logo_w = Cm(2.0)
            logo_h = Cm(2.0)
            logo_l = (W - logo_w) / 2
            logo_t = Cm(0.5)
            slide.shapes.add_picture(logo_path, logo_l, logo_t, logo_w, logo_h)
        except Exception:
            add_textbox(slide, company_name,
                        0, Cm(0.3), W, Cm(1.0),
                        font_size=13, bold=True, color=WHITE)
    else:
        add_textbox(slide, company_name,
                    0, Cm(0.3), W, Cm(1.0),
                    font_size=13, bold=True, color=WHITE)

    add_textbox(slide, company_name,
                0, Cm(1.6), W, Cm(1.0),
                font_size=12, bold=True, color=WHITE)

    add_textbox(slide, "CERTIFICATE OF INTERNSHIP",
                Cm(1), Cm(3.5), W - Cm(2), Cm(1.2),
                font_size=24, bold=True, color=GOLD)

    add_textbox(slide, "This is to certify that",
                Cm(1), Cm(4.9), W - Cm(2), Cm(0.8),
                font_size=12, color=MID_GRAY)

    add_textbox(slide, intern_name,
                Cm(1), Cm(5.7), W - Cm(2), Cm(2.0),
                font_size=get_font_size_for_name(intern_name),
                bold=True, color=DARK_NAVY)

    add_rectangle(slide, W / 4, Cm(7.8), W / 2, Pt(2), fill_color=GOLD)

    body = (
        f"successfully completed an internship at {company_name}\n"
        f"from {start_date} to {end_date}\n"
        f"in the position of {position}"
    )
    if department:
        body += f"  |  Department: {department}"
    if project_name:
        body += f"  |  Project: {project_name}"

    add_textbox(slide, body,
                Cm(2), Cm(8.2), W - Cm(4), Cm(2.2),
                font_size=11, color=MID_GRAY)

    if description:
        desc_text = (
            f"During the internship, {intern_name} contributed to {description} "
            f"and demonstrated professionalism, responsibility, and a strong willingness to learn."
        )
        add_textbox(slide, desc_text,
                    Cm(2.5), Cm(10.5), W - Cm(5), Cm(2.0),
                    font_size=10, italic=True, color=MID_GRAY)

    footer_top = H - Cm(2.5)

    add_textbox(slide, f"Issued: {issue_date}",
                Cm(1.5), footer_top, Cm(8), Cm(0.8),
                font_size=10, color=WHITE, align=PP_ALIGN.LEFT)

    if certificate_number:
        add_textbox(slide, f"Certificate No: {certificate_number}",
                    Cm(1.5), footer_top + Cm(0.7), Cm(8), Cm(0.8),
                    font_size=9, color=LIGHT_GOLD, align=PP_ALIGN.LEFT)

    sig_text = (
        f"________________________\n"
        f"{signatory_name}\n"
        f"{signatory_position}\n"
        f"{company_name}"
    )
    add_textbox(slide, sig_text,
                W - Cm(10), footer_top - Cm(0.5), Cm(9), Cm(3.0),
                font_size=10, color=WHITE)

    safe_name = sanitize_filename(intern_name)
    date_str  = issue_date_obj.strftime("%Y-%m-%d")
    filename  = f"Certificate_PPTX_{safe_name}_{date_str}.pptx"
    filepath  = get_unique_filepath(output_folder, filename)
    prs.save(filepath)

    return filepath