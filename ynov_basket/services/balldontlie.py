from typing import Dict, Any, Optional, Tuple
import requests
from flask import current_app

def api_headers() -> Dict[str, str]:
    key = current_app.config.get("BALLDONTLIE_API_KEY", "")
    return {"Authorization": key}

def api_get(path: str, params: Optional[Dict[str, Any]] = None) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    base = current_app.config["API_BASE"]
    url = f"{base}{path}"
    try:
        resp = requests.get(url, headers=api_headers(), params=params, timeout=15)
        if resp.status_code == 429:
            return None, "Trop de requêtes (429). Réessayez dans quelques secondes."
        if resp.status_code == 401:
            return None, "Non autorisé (401). Vérifiez BALLDONTLIE_API_KEY dans .env."
        if resp.status_code >= 400:
            return None, f"Erreur API {resp.status_code}: {resp.text}"
        return resp.json(), None
    except requests.RequestException as e:
        return None, f"Erreur réseau: {e}"
