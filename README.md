# 📄 PDF Q&A — RAG Application

Ask questions about any PDF document and get accurate answers powered by AI.

## 🎯 What Problem It Solves
Reading long PDFs (research papers, roadmaps, manuals) is time-consuming.
This app lets you upload any PDF and ask questions in plain English — instantly.

## 🏗️ Architecture
## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| Frontend | Angular 21 |
| Backend | FastAPI (Python) |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Vector DB | FAISS |
| LLM | Groq API (llama-3.3-70b-versatile) |

## 🔄 How RAG Pipeline Works
1. **Upload** — PDF is read and split into 500-word chunks
2. **Embed** — Each chunk is converted to a 384-dim vector
3. **Index** — Vectors stored in FAISS for fast similarity search
4. **Query** — User question is embedded and matched against chunks
5. **Generate** — Top 3 relevant chunks sent to Groq LLM with the question
6. **Answer** — LLM responds using only the retrieved context

## ✨ Features
- 📤 PDF upload and auto-indexing
- 💬 Chat history (multiple Q&A pairs)
- 🔍 Source chunks display (see exactly where the answer came from)
- ⚡ Fast responses via Groq API

## 🚀 Run Locally

### Backend
```bash
cd rag-api
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd pdf-qa-frontend
npm install
ng serve
```

### Environment Variables
Create a `.env` file in `rag-api/`:

## 📸 Screenshots
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/09981e60-6807-4bc0-9bf5-c7f7b97a37ae" />



## 🙋 Author
Jaldeep Sathvara — Full Stack + GenAI Engineer
[LinkedIn](https://www.linkedin.com/in/jaldeep-sathvara-479281234) | [GitHub](https://github.com/jaldeepsathvara)
