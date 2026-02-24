"""
Módulo de extracción via n8n webhook.
Envía el HTML al webhook y retorna la respuesta tal cual.
"""

import requests
from typing import Dict
from fastapi import HTTPException


def extract_with_n8n(html: str, webhook_url: str) -> Dict:
    """
    Envía el HTML al webhook de n8n y retorna la respuesta.

    Args:
        html: HTML del comprobante
        webhook_url: URL del webhook de n8n

    Returns:
        La respuesta del webhook de n8n
    """
    try:
        response = requests.post(
            webhook_url,
            json={"html": html},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail=f"No se pudo conectar al webhook de n8n en: {webhook_url}",
        )
    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="El webhook de n8n tardó demasiado en responder (timeout 30s)",
        )
    except requests.exceptions.HTTPError as e:
        raise HTTPException(
            status_code=502,
            detail=f"n8n respondió con error: {e.response.status_code} - {e.response.text[:200]}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error inesperado al llamar n8n: {str(e)}"
        )
