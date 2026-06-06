import streamlit as st
import os
from datetime import date
from utils.certificate_generator import generate_certificate
from utils.validation import validate_certificate_inputs

OUTPUT_FOLDER = "generated_documents"

st.set_page_config(
    page_title="Internship Document Generator",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Internship Document Generator")
st.caption("All documents are generated locally. No data is sent to the internet.")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["🏠 Home", "📄 Certificate Generator", "📁 Generated Documents"])

if page == "🏠 Home":
    st.header("Welcome!")
    st.write("""
    This application helps you generate professional internship documents.
    
    **What you can generate:**
    - ✅ Internship Certificate (Word Document)
    
    **Coming soon:**
    - 📝 Letter of Recommendation
    - 📊 PowerPoint Certificate
    - 📄 PDF Export
    
    **To get started:**
    1. Click **Certificate Generator** in the sidebar
    2. Fill in the company and intern details
    3. Click **Generate Certificate**
    4. Download your document
    """)
    st.info("🔒 Privacy: This app runs 100% locally. No internet connection is used.")

elif page == "📄 Certificate Generator":
    st.header("📄 Certificate Generator")

    with st.expander("🏢 Company Settings", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            company_name = st.text_input("Company Name *", placeholder="e.g. Acme Corporation")
            company_address = st.text_input("Company Address", placeholder="e.g. 123 Main Street, City")
        with col2:
            signatory_name = st.text_input("Signatory Name *", placeholder="e.g. John Smith")
            signatory_position = st.text_input("Signatory Position *", placeholder="e.g. HR Manager")

        logo_file = st.file_uploader("Company Logo (PNG or JPG)", type=["png", "jpg", "jpeg"])

    with st.expander("👤 Intern Details", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            intern_name = st.text_input("Intern's Full Name *", placeholder="e.g. Jane Doe")
            position = st.text_input("Position *", placeholder="e.g. Software Engineer Intern")
            department = st.text_input("Department *", placeholder="e.g. Engineering")
            project_name = st.text_input("Project Name", placeholder="e.g. Mobile App Development")
        with col2:
            start_date = st.date_input("Internship Start Date *", value=date.today())
            end_date = st.date_input("Internship End Date *", value=date.today())
            issue_date = st.date_input("Date of Issue *", value=date.today())
            certificate_number = st.text_input("Certificate Number (optional)", placeholder="e.g. CERT-2026-001")

        description = st.text_area(
            "Short Description of Intern's Work *",
            placeholder="e.g. developing new features for the company mobile application",
            max_chars=500,
            height=100
        )
        st.caption(f"Characters used: {len(description)}/500")

    with st.expander("⚙️ Document Settings", expanded=False):
        date_format = st.selectbox(
            "Date Format",
            ["Month DD, YYYY", "DD Month YYYY", "YYYY-MM-DD"],
            index=0
        )

    st.divider()

    if st.button("🎓 Generate Certificate", type="primary", use_container_width=True):
        data = {
            "intern_name": intern_name,
            "company_name": company_name,
            "position": position,
            "department": department,
            "project_name": project_name,
            "description": description,
            "start_date": start_date,
            "end_date": end_date,
            "issue_date": issue_date,
            "certificate_number": certificate_number,
            "signatory_name": signatory_name,
            "signatory_position": signatory_position,
        }

        errors = validate_certificate_inputs(data)

        if errors:
            st.error("Please fix the following errors:")
            for error in errors:
                st.write(f"• {error}")
        else:
            logo_path = None
            if logo_file is not None:
                logo_save_path = os.path.join("assets", logo_file.name)
                os.makedirs("assets", exist_ok=True)
                with open(logo_save_path, "wb") as f:
                    f.write(logo_file.getbuffer())
                logo_path = logo_save_path

            with st.spinner("Generating certificate..."):
                try:
                    filepath = generate_certificate(
                        data=data,
                        output_folder=OUTPUT_FOLDER,
                        date_format=date_format,
                        logo_path=logo_path
                    )

                    st.success(f"✅ Certificate generated successfully!")
                    st.write(f"📁 Saved to: `{filepath}`")

                    with open(filepath, "rb") as f:
                        file_bytes = f.read()

                    st.download_button(
                        label="⬇️ Download Certificate (Word)",
                        data=file_bytes,
                        file_name=os.path.basename(filepath),
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.write("Please check all fields and try again.")

elif page == "📁 Generated Documents":
    st.header("📁 Generated Documents")

    if not os.path.exists(OUTPUT_FOLDER):
        st.info("No documents generated yet. Go to Certificate Generator to create one!")
    else:
        files = os.listdir(OUTPUT_FOLDER)
        if not files:
            st.info("No documents generated yet. Go to Certificate Generator to create one!")
        else:
            st.write(f"Found **{len(files)}** document(s):")
            for filename in sorted(files, reverse=True):
                filepath = os.path.join(OUTPUT_FOLDER, filename)
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.write(f"📄 {filename}")
                with col2:
                    with open(filepath, "rb") as f:
                        st.download_button(
                            label="⬇️ Download",
                            data=f.read(),
                            file_name=filename,
                            key=filename
                        )


import streamlit as st
import os
from datetime import date
from utils.certificate_generator import generate_certificate
from utils.recommendation_generator import generate_recommendation
from utils.validation import validate_certificate_inputs, validate_recommendation_inputs
from utils.file_helpers import format_date

OUTPUT_FOLDER = "generated_documents"

st.set_page_config(
    page_title="Internship Document Generator",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Internship Document Generator")
st.caption("All documents are generated locally. No data is sent to the internet.")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", [
    "🏠 Home",
    "📄 Certificate Generator",
    "📝 Recommendation Letter",
    "📁 Generated Documents"
])

# ─────────────────────────────────────────
# HOME PAGE
# ─────────────────────────────────────────
if page == "🏠 Home":
    st.header("Welcome!")
    st.write("""
    This application helps you generate professional internship documents.

    **What you can generate:**
    - ✅ Internship Certificate (Word Document)
    - ✅ Letter of Recommendation (Word Document)

    **Coming soon:**
    - 📊 PowerPoint Certificate
    - 📄 PDF Export

    **To get started:**
    1. Click **Certificate Generator** or **Recommendation Letter** in the sidebar
    2. Fill in the company and intern details
    3. Click the Generate button
    4. Download your document
    """)
    st.info("🔒 Privacy: This app runs 100% locally. No internet connection is used.")

# ─────────────────────────────────────────
# CERTIFICATE GENERATOR
# ─────────────────────────────────────────
elif page == "📄 Certificate Generator":
    st.header("📄 Certificate Generator")

    with st.expander("🏢 Company Settings", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            company_name = st.text_input("Company Name *", placeholder="e.g. Acme Corporation", key="cert_company")
            company_address = st.text_input("Company Address", placeholder="e.g. 123 Main Street, City", key="cert_address")
        with col2:
            signatory_name = st.text_input("Signatory Name *", placeholder="e.g. John Smith", key="cert_sig_name")
            signatory_position = st.text_input("Signatory Position *", placeholder="e.g. HR Manager", key="cert_sig_pos")

        logo_file = st.file_uploader("Company Logo (PNG or JPG)", type=["png", "jpg", "jpeg"], key="cert_logo")

    with st.expander("👤 Intern Details", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            intern_name = st.text_input("Intern's Full Name *", placeholder="e.g. Jane Doe", key="cert_intern")
            position = st.text_input("Position *", placeholder="e.g. Software Engineer Intern", key="cert_pos")
            department = st.text_input("Department *", placeholder="e.g. Engineering", key="cert_dept")
            project_name = st.text_input("Project Name", placeholder="e.g. Mobile App Development", key="cert_proj")
        with col2:
            start_date = st.date_input("Internship Start Date *", value=date.today(), key="cert_start")
            end_date = st.date_input("Internship End Date *", value=date.today(), key="cert_end")
            issue_date = st.date_input("Date of Issue *", value=date.today(), key="cert_issue")
            certificate_number = st.text_input("Certificate Number (optional)", placeholder="e.g. CERT-2026-001", key="cert_num")

        description = st.text_area(
            "Short Description of Intern's Work *",
            placeholder="e.g. developing new features for the company mobile application",
            max_chars=500,
            height=100,
            key="cert_desc"
        )
        st.caption(f"Characters used: {len(description)}/500")

    with st.expander("⚙️ Document Settings", expanded=False):
        date_format = st.selectbox(
            "Date Format",
            ["Month DD, YYYY", "DD Month YYYY", "YYYY-MM-DD"],
            index=0,
            key="cert_date_fmt"
        )

    st.divider()

    if st.button("🎓 Generate Certificate", type="primary", use_container_width=True):
        data = {
            "intern_name": intern_name,
            "company_name": company_name,
            "company_address": company_address,
            "position": position,
            "department": department,
            "project_name": project_name,
            "description": description,
            "start_date": start_date,
            "end_date": end_date,
            "issue_date": issue_date,
            "certificate_number": certificate_number,
            "signatory_name": signatory_name,
            "signatory_position": signatory_position,
        }

        errors = validate_certificate_inputs(data)

        if errors:
            st.error("Please fix the following errors:")
            for error in errors:
                st.write(f"• {error}")
        else:
            logo_path = None
            if logo_file is not None:
                logo_save_path = os.path.join("assets", logo_file.name)
                os.makedirs("assets", exist_ok=True)
                with open(logo_save_path, "wb") as f:
                    f.write(logo_file.getbuffer())
                logo_path = logo_save_path

            with st.spinner("Generating certificate..."):
                try:
                    filepath = generate_certificate(
                        data=data,
                        output_folder=OUTPUT_FOLDER,
                        date_format=date_format,
                        logo_path=logo_path
                    )

                    st.success(f"✅ Certificate generated successfully!")
                    st.write(f"📁 Saved to: `{filepath}`")

                    with open(filepath, "rb") as f:
                        file_bytes = f.read()

                    st.download_button(
                        label="⬇️ Download Certificate (Word)",
                        data=file_bytes,
                        file_name=os.path.basename(filepath),
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.write("Please check all fields and try again.")

# ─────────────────────────────────────────
# RECOMMENDATION LETTER
# ─────────────────────────────────────────
elif page == "📝 Recommendation Letter":
    st.header("📝 Letter of Recommendation Generator")

    with st.expander("🏢 Company Settings", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            company_name = st.text_input("Company Name *", placeholder="e.g. Acme Corporation", key="rec_company")
            company_address = st.text_input("Company Address", placeholder="e.g. 123 Main Street, City", key="rec_address")
            company_email = st.text_input("Company Email", placeholder="e.g. hr@acme.com", key="rec_email")
        with col2:
            company_website = st.text_input("Company Website", placeholder="e.g. www.acme.com", key="rec_website")
            company_phone = st.text_input("Company Phone", placeholder="e.g. +1 234 567 8900", key="rec_phone")
            signatory_name = st.text_input("Signatory Name *", placeholder="e.g. John Smith", key="rec_sig_name")
            signatory_position = st.text_input("Signatory Position *", placeholder="e.g. HR Manager", key="rec_sig_pos")

        logo_file = st.file_uploader("Company Logo (PNG or JPG)", type=["png", "jpg", "jpeg"], key="rec_logo")

    with st.expander("👤 Intern Details", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            intern_name = st.text_input("Intern's Full Name *", placeholder="e.g. Jane Doe", key="rec_intern")
            position = st.text_input("Position *", placeholder="e.g. Software Engineer Intern", key="rec_pos")
            department = st.text_input("Department", placeholder="e.g. Engineering", key="rec_dept")
            project_name = st.text_input("Project Name", placeholder="e.g. Mobile App Development", key="rec_proj")
        with col2:
            start_date = st.date_input("Internship Start Date *", value=date.today(), key="rec_start")
            end_date = st.date_input("Internship End Date *", value=date.today(), key="rec_end")
            issue_date = st.date_input("Date of Issue *", value=date.today(), key="rec_issue")

    with st.expander("📋 Internship Details", expanded=True):
        responsibilities = st.text_area(
            "Main Responsibilities *",
            placeholder="e.g. designing and developing REST APIs, writing unit tests, and collaborating with the senior engineering team",
            height=100,
            key="rec_resp"
        )
        skills = st.text_area(
            "Technical or Professional Skills",
            placeholder="e.g. Python, Django, problem solving, and teamwork",
            height=80,
            key="rec_skills"
        )
        strengths = st.text_area(
            "Personal Strengths",
            placeholder="e.g. strong communication skills, attention to detail, and a proactive attitude",
            height=80,
            key="rec_strengths"
        )
        achievements = st.text_area(
            "Main Achievements",
            placeholder="e.g. successfully delivering the API module ahead of schedule",
            height=80,
            key="rec_ach"
        )
        performance_comments = st.text_area(
            "Performance Comments",
            placeholder="e.g. consistently received positive feedback from the team and exceeded expectations",
            height=80,
            key="rec_perf"
        )
        recommendation_statement = st.text_area(
            "Final Recommendation Statement",
            placeholder="e.g. I strongly recommend Jane for any future academic or professional opportunities.",
            height=80,
            key="rec_stmt"
        )

    with st.expander("⚙️ Document Settings", expanded=False):
        date_format = st.selectbox(
            "Date Format",
            ["Month DD, YYYY", "DD Month YYYY", "YYYY-MM-DD"],
            index=0,
            key="rec_date_fmt"
        )

    st.divider()

    if st.button("📝 Generate Recommendation Letter", type="primary", use_container_width=True):
        data = {
            "intern_name": intern_name,
            "company_name": company_name,
            "company_address": company_address,
            "company_email": company_email,
            "company_website": company_website,
            "company_phone": company_phone,
            "position": position,
            "department": department,
            "project_name": project_name,
            "responsibilities": responsibilities,
            "skills": skills,
            "strengths": strengths,
            "achievements": achievements,
            "performance_comments": performance_comments,
            "recommendation_statement": recommendation_statement,
            "start_date": start_date,
            "end_date": end_date,
            "issue_date": issue_date,
            "signatory_name": signatory_name,
            "signatory_position": signatory_position,
        }

        errors = validate_recommendation_inputs(data)

        if errors:
            st.error("Please fix the following errors:")
            for error in errors:
                st.write(f"• {error}")
        else:
            logo_path = None
            if logo_file is not None:
                logo_save_path = os.path.join("assets", logo_file.name)
                os.makedirs("assets", exist_ok=True)
                with open(logo_save_path, "wb") as f:
                    f.write(logo_file.getbuffer())
                logo_path = logo_save_path

            with st.spinner("Generating recommendation letter..."):
                try:
                    filepath = generate_recommendation(
                        data=data,
                        output_folder=OUTPUT_FOLDER,
                        date_format=date_format,
                        logo_path=logo_path
                    )

                    st.success(f"✅ Recommendation letter generated successfully!")
                    st.write(f"📁 Saved to: `{filepath}`")

                    with open(filepath, "rb") as f:
                        file_bytes = f.read()

                    st.download_button(
                        label="⬇️ Download Recommendation Letter (Word)",
                        data=file_bytes,
                        file_name=os.path.basename(filepath),
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.write("Please check all fields and try again.")

# ─────────────────────────────────────────
# GENERATED DOCUMENTS
# ─────────────────────────────────────────
elif page == "📁 Generated Documents":
    st.header("📁 Generated Documents")

    if not os.path.exists(OUTPUT_FOLDER):
        st.info("No documents generated yet.")
    else:
        files = os.listdir(OUTPUT_FOLDER)
        if not files:
            st.info("No documents generated yet.")
        else:
            st.write(f"Found **{len(files)}** document(s):")
            for filename in sorted(files, reverse=True):
                filepath = os.path.join(OUTPUT_FOLDER, filename)
                col1, col2 = st.columns([3, 1])
                with col1:
                    if "Certificate" in filename:
                        st.write(f"🎓 {filename}")
                    else:
                        st.write(f"📝 {filename}")
                with col2:
                    with open(filepath, "rb") as f:
                        st.download_button(
                            label="⬇️ Download",
                            data=f.read(),
                            file_name=filename,
                            key=filename
                        )