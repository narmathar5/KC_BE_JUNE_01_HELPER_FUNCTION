import jwt
from jwt import PyJWKClient

from authlib.exceptions import UnauthorizedException

class JWKSClient:
    def __init__(self, jwks_url: str) -> None:
        self.client = PyJWKClient(jwks_url)

    def get_signing_key(self, token: str) -> object:
        try:
            signing_key = self.client.get_signing_key_from_jwt(token)
            return signing_key.key
        except jwt.PyJWKClientError as exc:
            raise UnauthorizedException("Unable to resolve JWKS signing key") from exc
        except jwt.InvalidTokenError as exc:
            raise UnauthorizedException("Invalid token header") from exc