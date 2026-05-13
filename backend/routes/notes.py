import os
import uuid
import shutil
from typing import List
from fastapi import APIRouter, HTTPException, Depends, UploadFile, File
from models import NoteCreate, NoteUpdate, NoteResponse, NoteListItem
from services import note_service
from routes.auth import get_current_user
from config import UPLOADS_DIR

router = APIRouter(prefix="/api/notes", tags=["notes"])


@router.get("", response_model=List[NoteListItem])
def list_notes(username: str = Depends(get_current_user)):
    return note_service.list_notes(username)


@router.post("", response_model=NoteResponse)
def create_note(body: NoteCreate, username: str = Depends(get_current_user)):
    return note_service.create_note(username, body.title, body.content)


@router.get("/search", response_model=List[NoteListItem])
def search_notes(q: str, username: str = Depends(get_current_user)):
    return note_service.search_notes(username, q)


@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: str, username: str = Depends(get_current_user)):
    note = note_service.get_note(username, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")
    return note


@router.put("/{note_id}", response_model=NoteResponse)
def update_note(note_id: str, body: NoteUpdate, username: str = Depends(get_current_user)):
    note = note_service.update_note(username, note_id, body.title, body.content)
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")
    return note


@router.delete("/{note_id}")
def delete_note(note_id: str, username: str = Depends(get_current_user)):
    if not note_service.delete_note(username, note_id):
        raise HTTPException(status_code=404, detail="笔记不存在")
    return {"ok": True}


@router.post("/upload/image")
async def upload_image(file: UploadFile = File(...), username: str = Depends(get_current_user)):
    ext = os.path.splitext(file.filename or "image.png")[1]
    if ext.lower() not in [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"]:
        raise HTTPException(status_code=400, detail="不支持的图片格式")
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = os.path.join(UPLOADS_DIR, filename)
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"url": f"/api/uploads/{filename}"}