from pydantic import BaseModel, EmailStr, Field, ConfigDict

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    favorite_genre_id: int | None = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenPair(BaseModel):
    access_token: str
    refresh_token: str

class TokenRefresh(BaseModel):
    refresh_token: str

# Пароль в схеме ответа не указываем, чтобы он не уходил клиенту
class UserRead(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    favorite_genre_id: int | None = None

    model_config = ConfigDict(from_attributes=True)

class UserUpdate(BaseModel):
    first_name: str | None = Field(None, min_length=1, max_length=50)
    last_name: str | None = Field(None, min_length=1, max_length=50)
    favorite_genre_id: int | None = None

class UserChangePassword(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=6)
