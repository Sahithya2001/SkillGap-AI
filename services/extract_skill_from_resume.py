from pypdf import PdfReader
from docx import Document
import io
import streamlit as st

def extract_resume_text(uploaded_file):

    file_extension = uploaded_file.name.split(".")[-1].lower()

    if file_extension == "pdf":

        pdf = PdfReader(uploaded_file)

        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

        return text

    elif file_extension == "docx":

        document = Document(uploaded_file)

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    else:
        raise ValueError(
            "Old .doc files are not supported by this extractor. "
            "Please upload a .docx or PDF file."
        )
    
def get_user_skills():

    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(

        "Upload Resume",

        type=["pdf", "docx"],

        label_visibility="collapsed"

    )

    st.caption("Supported formats: PDF, DOCX")

    st.write("Or enter your skills manually")

    manual_skills = st.text_area(

        "Paste Your Current Skills Here",

        height=150,

        placeholder="Paste your current skills..."

    )

    if uploaded_file is not None:

        try:

            skills = extract_resume_text(uploaded_file)

            return skills

        except Exception as e:

            st.error(f"Resume reading error: {e}")

            return ""

    return manual_skills


