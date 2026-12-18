
import streamlit as st
import os
from summarizer import generate_summary
from pdf_reader import extract_text_from_pdf
from preprocessing import preprocess_text

st.set_page_config(
    page_title="Academic Document Summarizer",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Academic Document Summarization")
st.write("Upload your academic PDF document to generate a summary using Transformer technology.")

st.divider()

uploaded_file = st.file_uploader(
    "Upload your academic PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success(f"Selected file: {uploaded_file.name}")

    if st.button("Generate Summary"):

        os.makedirs("uploads", exist_ok=True)

        file_path = os.path.join("uploads", uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        with st.spinner("Extracting text and generating summary. Please wait..."):

            extracted_text = extract_text_from_pdf(file_path)

            if not extracted_text.strip():
                st.error("No readable text found in the PDF.")
            else:
                cleaned_text = preprocess_text(extracted_text)
                summary = generate_summary(cleaned_text)

                st.success("Summary generated successfully!")

                st.subheader("Generated Summary")
                st.write(summary)

                st.download_button(
                    "Download Summary",
                    summary,
                    file_name="academic_summary.txt"
                )
