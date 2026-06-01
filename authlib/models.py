from pydantic import BaseModel, Field
from typing import Any

class AuthenticatedUser(BaseModel):
    subject: str = Field(alias="sub")
    username: str | None = Field(default=None, alias="preferred_username")
    email: str | None = None
    audience: str | list[str] | None = Field(default=None, alias="aud")

    realm_roles: list[str] = Field(default_factory=list)
    client_roles: dict[str, list[str]] = Field(default_factory=dict)
    groups: list[str] = Field(default_factory=list)

    raw_token: dict[str, Any] = Field(default_factory=dict)