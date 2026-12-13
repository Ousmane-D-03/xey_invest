from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    secteur_activite: str | None = None

class UserLogin(BaseModel):
    email: str
    password: str

    