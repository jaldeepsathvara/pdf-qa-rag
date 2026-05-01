from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import rag

app = FastAPI()

#allow angular frontend to call this api
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#Response/Request models
class IndexRequest(BaseModel):
    chunks: list[str]

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str

@app.post("/index")
def index_document(req: IndexRequest):
    rag.build_index(req.chunks)
    return {"message":f"Indexed {len(req.chunks)} chunks"}

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    contents = await file.read()
    chunks = rag.extract_chunks_from_pdf(contents)
    rag.build_index(chunks)
    return {"message":f"PDF Indexed successfully","total_chunks": len(chunks)}

class AskResponse(BaseModel):
    answer: str
    sources: list[str]

@app.post("/ask", response_model=AskResponse)
def ask_question(req: AskRequest):
    result = rag.ask(req.question)
    return AskResponse(answer=result["answer"], sources=result["sources"])