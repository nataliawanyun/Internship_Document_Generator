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