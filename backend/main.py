from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI(title="Phase 1 API", description="API for Phase 1 of the project", version="1.0")

@app.get("/ping")

def ping():
    return {"message": "pong"}

class SumarizeInput(BaseModel):
    text: str
    words: int = 50

@app.post("/sumarize")
def sumarize(payload: SumarizeInput):
    words=payload.text.split()
    return {
        "summary": " ".join(words[:payload.words])}