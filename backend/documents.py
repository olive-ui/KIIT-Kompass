from fastapi import APIRouter, UploadFile, File, HTTPException
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

router = APIRouter(tags=["Documents"])


@router.get("/documents")
def get_documents():

    response = supabase.table("documents") \
        .select("*") \
        .order("created_at", desc=True) \
        .execute()

    return response.data


@router.get("/documents/{doc_id}")
def get_document(doc_id: str):

    response = supabase.table("documents") \
        .select("*") \
        .eq("id", doc_id) \
        .single() \
        .execute()

    return response.data


@router.post("/upload_document")
def upload_document(file: UploadFile = File(...)):

    file_bytes = file.file.read()

    supabase.storage.from_("documents").upload(
        file.filename,
        file_bytes
    )

    file_url = supabase.storage.from_("documents").get_public_url(file.filename)

    supabase.table("documents").insert({
        "title": file.filename,
        "file_url": file_url
    }).execute()

    return {"message": "Document uploaded successfully"}


@router.delete("/documents/{doc_id}")
def delete_document(doc_id: str):

    response = supabase.table("documents") \
        .select("*") \
        .eq("id", doc_id) \
        .single() \
        .execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Document not found")

    file_url = response.data["file_url"]

    filename = file_url.split("/")[-1]

    supabase.storage.from_("documents").remove([filename])

    supabase.table("documents") \
        .delete() \
        .eq("id", doc_id) \
        .execute()

    return {"message": "Document deleted successfully"}