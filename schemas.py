from pydantic import BaseModel, Field, ConfigDict


class CreateNoteProtected(BaseModel) : 
    title: str = Field(min_length=1, max_length=50)
    description: str = Field(min_length=2)
    
class CreateNote(CreateNoteProtected):
    user_id: int


class UpdateNote(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = Field(default=None, min_length=2)


class NoteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title: str = Field(min_length=1, max_length=50)
    description: str = Field(min_length=2)
    id: int


class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=8, max_length=50)


class UserResponse(BaseModel):
    username: str
    id: int


class UserLogin(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=8, max_length=50)
