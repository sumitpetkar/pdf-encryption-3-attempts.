from PyPDF2 import PdfReader

input_pdf = r'C:\Users\Sumit\OneDrive\Desktop\pdf\try1.pdf'

try:
    reader = PdfReader(input_pdf)
    print(f"Number of pages: {len(reader.pages)}")
except Exception as e:
    print(f"Error reading PDF: {e}")
