from supabase import create_client
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from transformers import pipeline
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

generator = pipeline(
    "text-generation",
    model="distilgpt2"
)


def get_answer(question: str):

    query_embedding = embedding_model.encode(question).tolist()

    response = supabase.rpc(
        "match_chunks",
        {
            "query_embedding": query_embedding,
            "match_threshold": 0.7,
            "match_count": 3
        }
    ).execute()

    matched_chunks = response.data or []

    if not matched_chunks:
        return "No relevant information found."

    context_text = ""

    for chunk in matched_chunks:

        context_text += chunk["chunk_text"] + "\n"

    prompt = f"""
Use the following context to answer the question.

Context:
{context_text}

Question:
{question}

Answer:
"""

    result = generator(
        prompt,
        max_length=200,
        num_return_sequences=1
    )

    generated_text = result[0]["generated_text"]

    answer = generated_text.replace(prompt, "").strip()

    return answer