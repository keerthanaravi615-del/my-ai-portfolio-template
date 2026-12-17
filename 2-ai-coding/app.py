
import streamlit as st
import pandas as pd
import tempfile
import os
from file_extract import read_invoice, extract_invoice_details

st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 AI Invoice Data Extractor")
st.write("Upload invoice PDFs and extract important billing information using Groq AI.")

st.divider()

uploaded_files = st.file_uploader(
    "Upload your invoice PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    st.write(f"Uploaded invoices: {len(uploaded_files)}")

    if len(uploaded_files) != 5:
        st.warning("Please upload 5 sample invoices for this project.")

    if st.button("Extract Invoice Details", type="primary"):
        results = []

        progress = st.progress(0)
        status = st.empty()

        for index, uploaded_file in enumerate(uploaded_files):
            status.write(f"Processing: {uploaded_file.name}")

            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:
                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                try:
                    invoice_text = read_invoice(temp_path)
                    details = extract_invoice_details(invoice_text)
                    details["file_name"] = uploaded_file.name
                    results.append(details)

                finally:
                    os.remove(temp_path)

            except Exception as error:
                st.error(f"Failed to process {uploaded_file.name}: {error}")

            progress.progress((index + 1) / len(uploaded_files))

        status.success("Invoice processing completed!")

        if results:
            df = pd.DataFrame(results)

            st.subheader("Extracted Invoice Information")

            columns = [
                "file_name",
                "company_name",
                "customer_name",
                "invoice_number",
                "invoice_date",
                "billing_address",
                "payment_method",
                "payment_status",
                "subtotal",
                "tax_amount",
                "total_amount",
                "currency",
                "due_date"
            ]

            df = df.reindex(columns=columns)

            st.dataframe(df, use_container_width=True)

            st.subheader("Invoice Summary")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Invoices Processed", len(df))

            with col2:
                total = pd.to_numeric(
                    df["total_amount"],
                    errors="coerce"
                ).sum()

                st.metric("Total Invoice Amount", f"{total:,.2f}")

            csv_data = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Extracted Data as CSV",
                data=csv_data,
                file_name="invoice_extracted_data.csv",
                mime="text/csv"
            )

else:
    st.info("Upload your five sample invoice PDF files to get started.")

st.divider()

st.caption("AI Invoice Data Extractor | Python + Streamlit + Groq AI")
