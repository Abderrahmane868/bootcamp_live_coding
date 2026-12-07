from fastapi import APIRouter, Query, Depends
from controllers import notes
import schemas
from config.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from dependencies.auth import check_auth

router = APIRouter()


@router.get("/")
async def get_notes(
    db: AsyncSession = Depends(get_db), title: str | None = Query(default=None)
):
    return await notes.get_notes(db, title)


@router.post("/", response_model=schemas.NoteResponse, status_code=201)
async def create_note(new_note: schemas.CreateNote, db: AsyncSession = Depends(get_db)):
    return await notes.create_note(new_note, db)


@router.delete("/", status_code=204)
async def delete(db: AsyncSession = Depends(get_db)):
    return await notes.delete_notes(db)


@router.post("/protected", status_code=201, response_model=schemas.NoteResponse)
async def create_note(
    new_note: schemas.CreateNoteProtected, user=Depends(check_auth), db=Depends(get_db)
):
    return await notes.create_note_protected(new_note, user, db)
