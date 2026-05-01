import requests

# Step 1: Index some chunks
requests.post("http://localhost:8000/index", json={
    "chunks": [
        "FAISS is used for similarity search.",
        "Groq provides fast LLM inference.",
        "FastAPI is a Python web framework.",
        "RAG combines retrieval with generation."
    ]
})

# Step 2: Ask a question
res = requests.post("http://localhost:8000/ask", json={
    "question": "What is Groq used for?"
})

print(res.json())  # {"answer": "Groq is used for fast LLM inference."}