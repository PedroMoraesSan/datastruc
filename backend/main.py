"""API FastAPI: POST /authenticate com upload de .txt.

Deploy (Railway): diretório backend/, comando de start típico:
  uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}

Frontend (Netlify): pasta frontend/ estática; ajuste API_BASE em app.js.
"""

from __future__ import annotations

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from authenticator import authenticate_lines

app = FastAPI(title="Autenticador Digital")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/authenticate")
async def authenticate(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Arquivo ausente")
    raw = await file.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    hashes = authenticate_lines(text)
    return {"hashes": hashes}


@app.get("/health")
def health():
    return {"status": "ok"}
