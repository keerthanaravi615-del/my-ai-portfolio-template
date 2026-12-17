
# AI Invoice Data Extractor – Project Log

## Project Information
- Project Name: AI Invoice Data Extractor
- Language: Python
- Frontend: Streamlit
- AI Provider: Groq API
- AI Model: openai/gpt-oss-120b
- PDF Processing: PyMuPDF

## Project Objective
To automatically extract important invoice information using Generative AI and reduce manual data entry.

## Information Extracted
- Company Name
- Customer Name
- Invoice Number
- Invoice Date
- Billing Address
- Payment Method
- Payment Status
- Subtotal
- GST / Tax Amount
- Total Amount
- Currency
- Due Date

## Sample Dataset
Five fictional PDF invoices are used for testing.

1. BrightTech Solutions
2. GreenLeaf Office Supplies
3. Metro Creative Agency
4. Sunrise Electrical Works
5. CloudNine Training Services

## Development Log

### Step 1 – Environment Setup
Installed Python libraries:
- Streamlit
- Groq
- Python-dotenv
- Pandas
- PyMuPDF

### Step 2 – AI Integration
Connected the application to the Groq API using an environment variable.

### Step 3 – PDF Extraction
Implemented PDF text extraction using PyMuPDF.

### Step 4 – AI Data Extraction
Created a prompt to extract structured invoice information in JSON format.

### Step 5 – Streamlit Interface
Created a web interface to upload invoices and display extracted information.

## Testing Log

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Upload invoice1.pdf | Accept PDF | Pending | Pending |
| Upload invoice2.pdf | Accept PDF | Pending | Pending |
| Upload invoice3.pdf | Accept PDF | Pending | Pending |
| Upload invoice4.pdf | Accept PDF | Pending | Pending |
| Upload invoice5.pdf | Accept PDF | Pending | Pending |
| Extract company name | Correct company name | Pending | Pending |
| Extract customer name | Correct customer name | Pending | Pending |
| Extract invoice amount | Correct total amount | Pending | Pending |
| Extract payment status | Correct payment status | Pending | Pending |
| Download CSV | Download extracted data | Pending | Pending |

## Challenges Faced
- Connecting the Groq API.
- Extracting structured information from PDF files.
- Handling AI-generated JSON responses.
- Ensuring extracted billing amounts are accurate.

## Future Improvements
- Support image-based invoices.
- Improve extraction accuracy.
- Add duplicate invoice detection.
- Add invoice search and filtering.
- Export results to Excel.

## Conclusion
The AI Invoice Data Extractor demonstrates how Generative AI can automate invoice information extraction. It combines Python, Streamlit, PyMuPDF, Pandas, and Groq AI to simplify invoice processing.
