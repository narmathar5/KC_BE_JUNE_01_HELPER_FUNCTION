from collections.abc import Callable
from fastapi import Depends, Header

from authlib.exceptions import UnauthorizedException, ForbiddenException
from authlib.models import AuthenticatedUser
from authlib.security import KeycloakTokenVerifier

class KeycloakAuth:
    def __init__(self, verifier: KeycloakTokenVerifier, client_id: str) -> None:
        self.verifier = verifier
        self.client_id = client_id

    async def current_user(
        self,
        authorization: str | None = Header(default=None),
    ) -> AuthenticatedUser:

        if not authorization or not authorization.startswith("Bearer "):
            raise UnauthorizedException("Missing Bearer token")

        token = authorization.removeprefix("Bearer ").strip()

        user = await self.verifier.verify_token(token)

        if not user:
            raise UnauthorizedException("Invalid user")

        return user

    def require_realm_role(self, roles: list[str]) -> Callable:
        async def dependency(
            user: AuthenticatedUser = Depends(self.current_user),
        ) -> AuthenticatedUser:

            if not set(roles).intersection(user.realm_roles):
                raise ForbiddenException(f"Missing realm role(s): {roles}")

            return user

        return dependency

    def require_client_role(self, roles: list[str]) -> Callable:
        async def dependency(
            user: AuthenticatedUser = Depends(self.current_user),
        ) -> AuthenticatedUser:

            client_roles = user.client_roles.get(self.client_id, [])

            if not set(roles).intersection(client_roles):
                raise ForbiddenException(f"Missing client role(s): {roles}")

            return user

        return dependency

    def require_group(self, groups: list[str]) -> Callable:
        async def dependency(
            user: AuthenticatedUser = Depends(self.current_user),
        ) -> AuthenticatedUser:

            if not set(user.groups).intersection(groups):
                raise ForbiddenException(f"Requires one of groups: {groups}")

            return user

        return dependency