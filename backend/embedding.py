from supabase import create_client
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Fetching chunks without embeddings...")

response = supabase.table("chunks") \
    .select("*") \
    .is_("embedding", None) \
    .execute()

chunks = response.data

print(f"Total chunks to embed: {len(chunks)}")

for chunk in chunks:

    chunk_id = chunk["id"]

    text = chunk["chunk_text"]

    print(f"Embedding chunk: {chunk_id}")

    embedding = model.encode(text).tolist()

    supabase.table("chunks") \
        .update({"embedding": embedding}) \
        .eq("id", chunk_id) \
        .execute()

    print("Stored embedding.")

print("\n✅ All embeddings generated successfully.")