from pydantic import BaseModel, Field

class UserSchema(BaseModel):
    login: str = Field(max_length=20)
    password: str = Field(max_length=20)