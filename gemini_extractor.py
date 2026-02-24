"""
Módulo de extracción via Google Gemini API.
Devuelve el mismo schema que adapt_to_transaction_schema del transformer.
"""

import json
import re
import google.generativeai as genai
from google.api_core import exceptions as google_exceptions
from bs4 import BeautifulSoup
from typing import Dict
from fastapi import HTTPException


def _html_to_text(html: str) -> str:
    """Convierte HTML a texto plano para pasarlo al modelo."""
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "meta", "noscript", "link", "img"]):
        tag.decompose()

    # Extraer datos de tablas estructurados (clave: valor)
    table_lines = []
    for table in soup.find_all("table"):
        for tr in table.find_all("tr"):
            cells = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
            if len(cells) >= 2:
                table_lines.append(f"{cells[0]}: {cells[1]}")

    text = soup.get_text(separator="\n", strip=True)
    text = re.sub(r"\n{3,}", "\n\n", text)

    if table_lines:
        return "\n".join(table_lines) + "\n\n" + text.strip()
    return text.strip()


# El prompt NO usa .format() para evitar conflictos con llaves JSON.
# El contenido del comprobante se concatena directamente al final.
EXTRACTION_PROMPT_PREFIX = """Eres un extractor de datos de comprobantes de transferencias bancarias peruanas.
Recibirás el texto de un email de confirmación de transferencia o pago.

Tu tarea: extraer los campos indicados y devolver SOLO un JSON válido, sin texto adicional.

Campos a extraer:
- transactionVariables.originAccount: cuenta/celular del remitente (string, null si no existe)
- transactionVariables.destinationAccount: cuenta/celular del destinatario (string, null si no existe)
- transactionVariables.amount: monto como número decimal (number, null si no existe)
- transactionVariables.currency: moneda como "PEN" o "USD" (string, null si no existe)
- transactionVariables.operationDate: fecha/hora ISO 8601 como "2025-12-21T08:08:00" (string, null si no existe)
- transactionVariables.operationNumber: número de operación solo dígitos (string, null si no existe)
- transactionType: tipo de transacción como "YAPEO", "TRANSFERENCIA", "BCP", etc. (string, null si no existe)
- confidence.amount: tu nivel de confianza en el monto del 0.0 al 1.0 (number)
- confidence.operationDate: tu nivel de confianza en la fecha del 0.0 al 1.0 (number)
- confidence.operationNumber: tu nivel de confianza en el número de operación del 0.0 al 1.0 (number)

IMPORTANTE:
- Devuelve ÚNICAMENTE JSON, sin markdown, sin explicaciones.
- Si un campo no está en el texto, usa null.
- No inventes datos que no estén en el texto.

TEXTO DEL COMPROBANTE:
"""


def extract_with_gemini(html: str, api_key: str) -> Dict:
    """
    Extrae datos de un recibo HTML usando Google Gemini.

    Args:
        html: HTML del comprobante
        api_key: Clave de API de Gemini

    Returns:
        Dict con el mismo schema que adapt_to_transaction_schema
    """
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.0-flash")

    text_content = _html_to_text(html)

    # Concatenación directa: sin .format() para evitar conflictos con llaves JSON
    prompt = EXTRACTION_PROMPT_PREFIX + text_content

    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.0,  # Sin creatividad, extracción pura
                max_output_tokens=1024,
                response_mime_type="application/json",  # Fuerza JSON válido siempre
            ),
        )
    except google_exceptions.ResourceExhausted as e:
        raise HTTPException(
            status_code=429,
            detail="Cuota de Gemini API agotada. Espera unos minutos o revisa tu plan en https://aistudio.google.com",
        )
    except google_exceptions.Unauthenticated:
        raise HTTPException(
            status_code=401,
            detail="GEMINI_API_KEY inválida o expirada. Verifica tu clave en .env",
        )
    except google_exceptions.InvalidArgument as e:
        raise HTTPException(
            status_code=400,
            detail=f"Argumento inválido en la solicitud a Gemini: {str(e)}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Error inesperado al llamar Gemini API: {str(e)[:300]}",
        )

    raw_text = response.text.strip()

    # Limpiar bloques markdown por si acaso (defensivo)
    raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text, flags=re.MULTILINE)
    raw_text = re.sub(r"\s*```\s*$", "", raw_text, flags=re.MULTILINE)
    raw_text = raw_text.strip()

    try:
        result = json.loads(raw_text)
    except json.JSONDecodeError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini devolvió una respuesta no parseable: {str(e)} | Raw: {raw_text[:300]}",
        )

    # Normalizar: garantizar que existan todas las claves del schema
    result.setdefault("transactionVariables", {})
    tv = result["transactionVariables"]
    tv.setdefault("originAccount", None)
    tv.setdefault("destinationAccount", None)
    tv.setdefault("amount", None)
    tv.setdefault("currency", None)
    tv.setdefault("operationDate", None)
    tv.setdefault("operationNumber", None)

    result.setdefault("transactionType", None)
    result.setdefault(
        "confidence",
        {
            "amount": 0.0,
            "operationDate": 0.0,
            "operationNumber": 0.0,
        },
    )

    return result
