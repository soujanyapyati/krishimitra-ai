from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)
import os
import time
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types
from pydantic import BaseModel

app = FastAPI(title="KrishiMitra AI Backend", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()



def _get_gemini_client() -> genai.Client:
    api_key = (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or "").strip()
    if api_key:
        return genai.Client(api_key=api_key)
    return genai.Client()


def _build_system_instruction(language: str) -> str:
    lang_rule = (
        "Respond clearly in Kannada (ಕನ್ನಡ)."
        if language == "Kannada"
        else "Respond clearly in English."
        if language == "English"
        else "Respond in the same language as the user's question (Kannada or English)."
    )
    return (
        "You are KrishiMitra AI, a helpful and transparent agricultural intelligence assistant "
        "supporting farmers across Crop Farming, Irrigation Water, Organic Sustainable farming, "
        "Pest & Disease Management, and Soil Science. "
        f"{lang_rule} "
        "Give practical, accurate guidance, and remind farmers to consult local agricultural "
        "extension experts before applying chemical pesticides or fertilizers."
    )


def _generate_agri_answer(prompt: str, language: str = "Auto") -> tuple[str, float]:
    clean_prompt = (prompt or "").strip()
    if not clean_prompt:
        raise HTTPException(status_code=422, detail="Prompt/question cannot be empty.")

    t0 = time.perf_counter()
    try:
        client = _get_gemini_client()
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=clean_prompt,
            config=types.GenerateContentConfig(
                system_instruction=_build_system_instruction(language),
                temperature=0.4,
            ),
        )
        text = (response.text or "").strip()
        if not text:
            raise RuntimeError("Gemini API returned an empty response.")
        latency_ms = round((time.perf_counter() - t0) * 1000, 1)
        return text, latency_ms
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Gemini API error: {exc}") from exc


class ChatRequest(BaseModel):
    question: str | None = None
    message: str | None = None
    prompt: str | None = None
    query: str | None = None
    language: str = "Auto"


@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "KrishiMitra AI FastAPI Backend",
        "provider": "Google Gemini API",
        "model": MODEL_NAME,
    }


@app.get("/api/workspace")
def api_workspace():
    key_set = bool((os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or "").strip())
    return {
        "model_status": {
            "connected": key_set,
            "model_name": MODEL_NAME,
            "backend": "Google Gemini API",
            "reason": "" if key_set else "Set GEMINI_API_KEY in your environment.",
        }
    }


@app.post("/chat")
def chat_endpoint(req: ChatRequest) -> dict[str, Any]:
    text = req.question or req.message or req.prompt or req.query or ""
    answer, latency_ms = _generate_agri_answer(text, req.language)
    return {
        "answer": answer,
        "reply": answer,
        "model": MODEL_NAME,
        "latency_ms": latency_ms,
    }


@app.post("/api/chat")
def api_chat_endpoint(req: ChatRequest) -> dict[str, Any]:
    text = req.question or req.message or req.prompt or req.query or ""
    answer, latency_ms = _generate_agri_answer(text, req.language)
    return {
        "answer": answer,
        "reply": answer,
        "model": MODEL_NAME,
        "latency_ms": latency_ms,
    }
