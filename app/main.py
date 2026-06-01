from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.deps import auth
from authlib.models import AuthenticatedUser

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/api/me")
async def read_current_user(
    current_user: AuthenticatedUser = Depends(auth.current_user)
    ) -> dict:
    return {
        "username": current_user.username, 
        "email": current_user.email, 
        "audience": current_user.audience,
        "realm_roles": current_user.realm_roles,
        "client_roles": current_user.client_roles,
        "groups": current_user.groups,    
    }

@app.get("/api/group")
async def read_finance_group(
    current_user: AuthenticatedUser = Depends(auth.require_group(["/FIN_ADMIN", "/FIN_USERS"]))
    ) -> dict:
    return {
        "message": "Welcome to the finance group!",
        "user": current_user.username,    
    }