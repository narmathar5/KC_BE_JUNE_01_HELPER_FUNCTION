from app.core.config import settings
from authlib import JWKSClient, KeycloakTokenVerifier, KeycloakAuth

jwks_client = JWKSClient(settings.KEYCLOAK_JWKS_URL)

token_verifier = KeycloakTokenVerifier(
    issuer=settings.KEYCLOAK_ISSUER,
    audience=settings.KEYCLOAK_AUDIENCE,
    client_id=settings.KEYCLOAK_CLIENT_ID,
    algorithms=settings.algorithms,
    jwks_client=jwks_client,
)

auth = KeycloakAuth(
    verifier=token_verifier,
    client_id=settings.KEYCLOAK_CLIENT_ID
)