import jwt
from authlib.exceptions import UnauthorizedException
from authlib.jwks import JWKSClient
from authlib.models import AuthenticatedUser

class KeycloakTokenVerifier:
    def __init__(
        self,
        issuer: str,
        audience: str,
        client_id: str,
        jwks_client: JWKSClient,
        algorithms: list[str],
    ) -> None:
        self.issuer = issuer
        self.audience = audience
        self.client_id = client_id
        self.jwks_client = jwks_client
        self.algorithms = algorithms

    async def verify_token(self, token: str) -> AuthenticatedUser:
        signing_key = self.jwks_client.get_signing_key(token)

        try:
            payload = jwt.decode(
                token,
                signing_key,
                algorithms=self.algorithms,
                issuer=self.issuer,
                audience=self.audience,
                options={
                    "verify_signature": True,
                    "verify_exp": True,
                    "verify_iss": True,
                    "verify_aud": True,
                },
            )

            # if "verify_aud": False, we need to manually check the audience claim
            # aud = payload.get("aud", [])
            # if isinstance(aud, str):
            #     aud = [aud]

            # if self.audience and self.audience not in aud:
            #     raise UnauthorizedException("Invalid audience")
        except jwt.ExpiredSignatureError:
            raise UnauthorizedException("Token expired")
        except jwt.InvalidAudienceError:
            raise UnauthorizedException("Invalid audience")
        except jwt.InvalidIssuerError:
            raise UnauthorizedException("Invalid issuer")
        except jwt.InvalidSignatureError:
            raise UnauthorizedException("Invalid signature")
        except jwt.DecodeError:
            raise UnauthorizedException("Malformed token")
        except jwt.InvalidTokenError:
            raise UnauthorizedException("Invalid token")

        return self._map_payload(payload)

    @staticmethod
    def _map_payload(payload: dict) -> AuthenticatedUser:
        resource_access = payload.get("resource_access", {})   # ✅ FIXED

        return AuthenticatedUser(
            sub=payload["sub"],
            preferred_username=payload.get("preferred_username"),
            email=payload.get("email"),
            aud=payload.get("aud"),
            realm_roles=payload.get("realm_access", {}).get("roles", []),
            client_roles={
                client: access.get("roles", [])
                for client, access in resource_access.items()
            },
            groups=payload.get("groups", []), # Change based on token structure
            raw_token=payload,
        )