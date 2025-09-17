from PyPDF2 import PdfReader, PdfWriter

input_pdf = r"C:\Users\Sumit\OneDrive\Desktop\pdf\try1.pdf"  # Your original PDF
output_pdf = "protected.pdf"
pdf_password = "sumit"  # Same password as in launcher

reader = PdfReader(input_pdf)
writer = PdfWriter()

for page in reader.pages:
    writer.add_page(page)

writer.encrypt(pdf_password)

with open(output_pdf, "wb") as f:
    writer.write(f)
