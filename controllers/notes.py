from fastapi import Query, status, HTTPException
from schemas import NoteResponse, UpdateNote, CreateNote, CreateNoteProtected
from models.note import Note
from models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, delete
notes = [
    {"id": 1, "title": "test", "description": "fastapi", "user_id": 1},
    {"id": 2, "title": "lll", "description": "fastapi", "user_id": 1},
]


async def get_notes(db:AsyncSession, title: str | None = Query(default=None)):
    if title is None : 
      notes = await db.execute(select(Note))
      notes = notes.scalars().all() 
      return  notes
    notes = await db.execute(select(Note).where(func.lower(Note.title).contains(title.lower())))
    notes = notes.scalars().all() 
    return  notes


async def delete_notes(db:AsyncSession):
    await db.execute(delete(Note))
    await db.commit()


def get_note_by_id(id: int):
    n = {}
    for note in notes:
        if note["id"] == id:
            n = note
            break
    return n


async def create_note(new_note: CreateNote, db:AsyncSession):
   
  
    new = Note(
      title=new_note.title,
      description=new_note.description,
      user_id=new_note.user_id
    )
    db.add(new)
    await db.commit()
    await db.refresh(new)
    return new



async def create_note_protected(new_note:CreateNoteProtected, user:User, db:AsyncSession) : 
    note = Note(
        title=new_note.title,
        description=new_note.description,
        user_id=user.id
    )
    db.add(note)
    await db.commit()
    await db.refresh(note)
    return note
    
    
def modify_request(id: int, updated_note: UpdateNote):
    n = {}
    for note in notes:
        if note["id"] == id:
            n = note
            break
    if n == {}:
        raise HTTPException(status_code=404, detail="no note with such id")

    if updated_note.title is not None:
        n["title"] = updated_note.title
    if updated_note.description is not None:
        n["description"] = updated_note.description
    notes[n["id"] - 1] = n
    return n
