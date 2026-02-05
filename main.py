from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import random

app = FastAPI()

API_KEY = "test123"

class AudioRequest(BaseModel):
    audio_url: str

@app.post("/detect-voice")
def detect_voice(data: AudioRequest, authorization: str = Header(None)):
    if authorization != f"Bearer {API_KEY}":
        raise HTTPException(status_code=401, detail="Invalid API Key")

    return {
        "result": random.choice(["AI_GENERATED", "HUMAN"]),
        "confidence": round(random.uniform(0.6, 0.95), 2)
    }
