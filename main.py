from fastapi import FastAPI
from contextlib import asynccontextmanager
from routers import notes, users
from config.db import Base, engine

from models.note import Note
from models.user import User

@asynccontextmanager
async def lifespan(_app=FastAPI):
    async with engine.begin() as connect:
        await connect.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

app.include_router(router=notes.router, prefix="/notes", tags=["notes_routers"])
app.include_router(router=users.router, prefix="/users", tags=["users_routers"])


@app.get("/health")
def get_health():
    return {"success": "app running"}
