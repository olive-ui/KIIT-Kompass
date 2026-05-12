from fastapi import APIRouter
from pydantic import BaseModel
from rag_services import get_answer
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

router = APIRouter(tags=["Chat"])


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    question = request.message

    answer = get_answer(question)

    supabase.table("chat_history").insert({
        "question": question,
        "answer": answer
    }).execute()

    return {
        "question": question,
        "answer": answer
    }


@router.get("/history")
def history():

    response = supabase.table("chat_history") \
        .select("*") \
        .order("created_at", desc=True) \
        .execute()

    return response.data