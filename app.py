from fastapi import FastAPI, UploadFile, File
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain_text_splitters import RecursiveCharacterTextSplitter
from prometheus_client import Counter, Histogram, generate_latest
from fastapi.responses import Response
from fastapi import Header, HTTPException


from langchain_core.documents import Document

import uvicorn
import os
import time
import logging

logging.basicConfig(
    filename="requests.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s"
)

app = FastAPI()
REQUEST_COUNT = Counter("requests_total", "Total API requests")
REQUEST_LATENCY = Histogram("request_latency_seconds", "Request latency")
API_KEY = "my-secret-key"   # change later

def verify_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")


DB_DIR = "vectordb"

llm = Ollama(model="mistral")
embeddings = OllamaEmbeddings(model="mistral")

if os.path.exists(DB_DIR):
    vectordb = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
else:
    vectordb = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), x_api_key: str = Header(...)):
    verify_key(x_api_key)


    if not file.filename.lower().endswith(".txt"):
        return {"error": "Only .txt files supported. Please upload a plain text file."}

    content = await file.read()

    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        try:
            text = content.decode("latin-1")  # fallback for weird encodings
        except Exception:
            return {"error": "Could not decode file. Please save it as UTF-8 text."}

    docs = splitter.split_text(text)
    documents = [Document(page_content=d) for d in docs]

    vectordb.add_documents(documents)
    vectordb.persist()

    return {"status": "uploaded", "chunks": len(documents)}


@app.get("/ask")
def ask(question: str, x_api_key: str = Header(...)):
    verify_key(x_api_key)

    REQUEST_COUNT.inc()

    start = time.time()

    results = vectordb.similarity_search(question, k=3)
    context = "\n".join([r.page_content for r in results])

    prompt = f"""
Answer using the context below:

{context}

Question: {question}
"""

    answer = llm.invoke(prompt)

    duration = time.time() - start
    REQUEST_LATENCY.observe(duration)

    logging.info(f"Q: {question} | time={round(duration,3)}s")

    return {
        "question": question,
        "answer": answer,
        "latency_seconds": round(duration,3),
        "sources": len(results)
    }



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
