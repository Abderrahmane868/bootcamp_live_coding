from fastapi import APIRouter, Query, Depends
from controllers import notes
import schemas
from config.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
router = APIRouter()


@router.get("/")
async def get_notes(db:AsyncSession=Depends(get_db),title: str | None = Query(default=None)):
    return await notes.get_notes(db,title)

@router.post("/")
async def create_note(new_note:schemas.CreateNote,db:AsyncSession=Depends(get_db)) :
  return await notes.create_note(new_note,db)

@router.delete("/")
async def delete(db:AsyncSession=Depends(get_db)) :
  return await notes.delete_notes(db)

