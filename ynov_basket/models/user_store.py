import json
import os
from typing import Dict, Any

USERS_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "users_store.json")
USERS_DB_PATH = os.path.normpath(USERS_DB_PATH)

def _ensure_file():
    if not os.path.exists(USERS_DB_PATH):
        with open(USERS_DB_PATH, "w", encoding="utf-8") as f:
            json.dump({}, f)

def load_users() -> Dict[str, Dict[str, Any]]:
    _ensure_file()
    with open(USERS_DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_users(data: Dict[str, Dict[str, Any]]):
    with open(USERS_DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
