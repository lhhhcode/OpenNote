import json
import os
from datetime import datetime
from typing import Optional, List
from config import USERS_FILE, NOTES_DIR
from auth import hash_password, verify_password


def _load_users() -> dict:
    if not os.path.exists(USERS_FILE):
        return {"users": []}
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_users(data: dict):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_user(username: str) -> Optional[dict]:
    data = _load_users()
    for user in data["users"]:
        if user["username"] == username:
            return user
    return None


def register_user(username: str, password: str) -> Optional[dict]:
    if get_user(username):
        return None
    user = {
        "username": username,
        "password_hash": hash_password(password),
        "created_at": datetime.utcnow().isoformat(),
    }
    data = _load_users()
    data["users"].append(user)
    _save_users(data)
    user_dir = os.path.join(NOTES_DIR, username)
    os.makedirs(user_dir, exist_ok=True)
    return {"username": user["username"], "created_at": user["created_at"]}


def authenticate_user(username: str, password: str) -> Optional[dict]:
    user = get_user(username)
    if not user or not verify_password(password, user["password_hash"]):
        return None
    return {"username": user["username"], "created_at": user["created_at"]}