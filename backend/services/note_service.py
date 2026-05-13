import json
import os
import uuid
from datetime import datetime
from typing import Optional, List
from config import NOTES_DIR


def _meta_path(username: str) -> str:
    return os.path.join(NOTES_DIR, username, ".meta.json")


def _load_meta(username: str) -> dict:
    path = _meta_path(username)
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_meta(username: str, meta: dict):
    path = _meta_path(username)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)


def _note_path(username: str, note_id: str) -> str:
    return os.path.join(NOTES_DIR, username, f"{note_id}.md")


def create_note(username: str, title: str, content: str = "") -> dict:
    note_id = uuid.uuid4().hex[:12]
    now = datetime.utcnow().isoformat()
    meta = _load_meta(username)
    meta[note_id] = {
        "title": title,
        "created_at": now,
        "updated_at": now,
    }
    _save_meta(username, meta)
    with open(_note_path(username, note_id), "w", encoding="utf-8") as f:
        f.write(content)
    return {"id": note_id, "title": title, "content": content, "created_at": now, "updated_at": now}


def get_note(username: str, note_id: str) -> Optional[dict]:
    meta = _load_meta(username)
    if note_id not in meta:
        return None
    file_path = _note_path(username, note_id)
    content = ""
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    return {
        "id": note_id,
        "title": meta[note_id]["title"],
        "content": content,
        "created_at": meta[note_id]["created_at"],
        "updated_at": meta[note_id]["updated_at"],
    }


def update_note(username: str, note_id: str, title: Optional[str] = None, content: Optional[str] = None) -> Optional[dict]:
    meta = _load_meta(username)
    if note_id not in meta:
        return None
    now = datetime.utcnow().isoformat()
    if title is not None:
        meta[note_id]["title"] = title
    meta[note_id]["updated_at"] = now
    _save_meta(username, meta)
    if content is not None:
        with open(_note_path(username, note_id), "w", encoding="utf-8") as f:
            f.write(content)
    return get_note(username, note_id)


def delete_note(username: str, note_id: str) -> bool:
    meta = _load_meta(username)
    if note_id not in meta:
        return False
    del meta[note_id]
    _save_meta(username, meta)
    file_path = _note_path(username, note_id)
    if os.path.exists(file_path):
        os.remove(file_path)
    return True


def list_notes(username: str, sort_by: str = "updated_at") -> List[dict]:
    meta = _load_meta(username)
    result = []
    for note_id, info in meta.items():
        result.append({
            "id": note_id,
            "title": info["title"],
            "created_at": info["created_at"],
            "updated_at": info["updated_at"],
        })
    result.sort(key=lambda x: x.get(sort_by, ""), reverse=True)
    return result


def search_notes(username: str, query: str) -> List[dict]:
    meta = _load_meta(username)
    result = []
    query_lower = query.lower()
    for note_id, info in meta.items():
        if query_lower in info["title"].lower():
            result.append({
                "id": note_id,
                "title": info["title"],
                "created_at": info["created_at"],
                "updated_at": info["updated_at"],
            })
            continue
        file_path = _note_path(username, note_id)
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                if query_lower in f.read().lower():
                    result.append({
                        "id": note_id,
                        "title": info["title"],
                        "created_at": info["created_at"],
                        "updated_at": info["updated_at"],
                    })
    result.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
    return result