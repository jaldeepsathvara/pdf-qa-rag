import os
import faiss
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

model = SentenceTransformer('all-MiniLM-L6-v2')
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#In memory store(later:load from saved FAISS index)
chunks = []
index = None

def build_index(text_chunks: list[str]):
    global chunks, index

    chunks = text_chunks
    embeddings = model.encode(chunks)
    faiss.normalize_L2(embeddings)

    d = embeddings.shape[1]
    index = faiss.IndexFlatIP(d)
    index.add(embeddings)

def ask(question: str):
    if index is None:
        return {"answer": "No document indexed yet.", "sources": []}

    query_vec = model.encode([question]).astype('float32')
    faiss.normalize_L2(query_vec)

    _, indices = index.search(query_vec, 3)
    retrieved_chunks = [chunks[i] for i in indices[0]]
    context = "\n\n".join(retrieved_chunks)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "Answer using only the context provided. If the answer isn't in the context, say 'I don't know'."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}"
            }
        ]
    )

    return {
        "answer": response.choices[0].message.content,
        "sources": retrieved_chunks
    }

def extract_chunks_from_pdf(file_bytes: bytes, chunk_size: int = 500) -> list[str]:
    import io
    reader = PdfReader(io.BytesIO(file_bytes))

    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + " "

    #Split into chunks
    words = full_text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks