from supabase import create_client
from dotenv import load_dotenv
import os
import pytesseract
from pdf2image import convert_from_path

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

pdf_path = "AI-2025.pdf"

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

poppler_path = r"C:\Users\KIIT0001\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"

document_id = "884bf274-6156-4c33-8d15-277a1af903c5"

print("Extracting text from PDF...")

pages = convert_from_path(
    pdf_path,
    dpi=300,
    poppler_path=poppler_path
)

full_text = ""

for i, page in enumerate(pages):

    text = pytesseract.image_to_string(page, lang="eng")

    full_text += text + "\n"

    print(f"Page {i+1} extracted")

clean_text = " ".join(full_text.split())

CHUNK_SIZE = 500

words = clean_text.split()

chunks = []

for i in range(0, len(words), CHUNK_SIZE):

    chunk = " ".join(words[i:i + CHUNK_SIZE])

    chunks.append(chunk)

print(f"\nTotal chunks created: {len(chunks)}")

for idx, chunk in enumerate(chunks):

    data = {
        "document_id": document_id,
        "chunk_text": chunk
    }

    supabase.table("chunks").insert(data).execute()

    print(f"Chunk {idx+1} stored")

print("\n✅ All chunks stored successfully.")