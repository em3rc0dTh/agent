import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from extractor import UltraReceiptExtractor, adapt_to_transaction_schema
from gemini_extractor import extract_with_gemini
from n8n_extractor import extract_with_n8n

load_dotenv()

app = FastAPI(title="Ultra Receipt Extractor API", version="2.0.0")

extractor = UltraReceiptExtractor()


# =========================
# MODELOS
# =========================
class ExtractRequest(BaseModel):
    html: str
    formato: Optional[str] = "dict"  # dict | json
    detalles: Optional[bool] = False
    provider: Optional[str] = "transformer"  # transformer | gemini | n8n


class BatchRequest(BaseModel):
    html_list: List[str]


# =========================
# ENDPOINTS
# =========================
@app.post("/extract")
def extract_receipt(req: ExtractRequest):
    if len(req.html.strip()) < 50:
        raise HTTPException(status_code=400, detail="HTML insuficiente")

    provider = (req.provider or "transformer").lower()

    if provider == "gemini":
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise HTTPException(
                status_code=500, detail="GEMINI_API_KEY no configurada en el servidor"
            )
        result = extract_with_gemini(req.html, api_key)
        return result

    if provider == "n8n":
        webhook_url = os.getenv("N8N_WEBHOOK_URL")
        if not webhook_url:
            raise HTTPException(
                status_code=500, detail="N8N_WEBHOOK_URL no configurada en el servidor"
            )
        return extract_with_n8n(req.html, webhook_url)

    # provider == "transformer" (comportamiento original)
    raw = extractor.analyze(req.html)
    adapted = adapt_to_transaction_schema(raw)
    return adapted


@app.post("/extract/batch")
def extract_batch(req: BatchRequest):
    if not req.html_list:
        raise HTTPException(status_code=400, detail="Lista vacía")

    df = extractor.analyze_batch(req.html_list)
    return df.to_dict(orient="records")


@app.get("/health")
def health():
    return {"status": "ok", "ai_available": extractor.ai_available}
