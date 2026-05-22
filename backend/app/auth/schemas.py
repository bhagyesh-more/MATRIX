from pydantic import BaseModel, EmailStr
from typing import List

class TokenPayload(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class OAuthRequest(BaseModel):
    provider: str
    redirect_uri: str

class TokenRefreshResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'

class AuthenticatedUser(BaseModel):
    id: str
    email: EmailStr
    role: str
    permissions: List[str]
