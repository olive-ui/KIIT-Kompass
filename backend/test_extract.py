from pdf2image import convert_from_path
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

pdf_path = "AI-2025.pdf"

pages = convert_from_path(
    pdf_path,
    poppler_path=r"C:\Users\KIIT0001\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"
)

for i, page in enumerate(pages):

    text = pytesseract.image_to_string(page)

    print(f"\n--- Page {i+1} ---\n")

    print(text[:500])