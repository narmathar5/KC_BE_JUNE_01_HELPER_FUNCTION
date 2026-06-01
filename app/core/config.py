import os

from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "FastAPI Application")
    BACKEND_CORS_ORIGINS: str = os.getenv("BACKEND_CORS_ORIGINS", "")
    
    KEYCLOAK_ISSUER: str = os.getenv("KEYCLOAK_ISSUER", "")
    KEYCLOAK_JWKS_URL: str = os.getenv("KEYCLOAK_JWKS_URL", "")
    KEYCLOAK_AUDIENCE: str = os.getenv("KEYCLOAK_AUDIENCE", "")
    KEYCLOAK_CLIENT_ID: str = os.getenv("KEYCLOAK_CLIENT_ID", "")
    KEYCLOAK_ALGORITHMS: str = os.getenv("KEYCLOAK_ALGORITHMS", "RS256")

    @property
    def cors_origins(self) -> list[str]:
        if self.BACKEND_CORS_ORIGINS:
            return [origin.strip() for origin in self.BACKEND_CORS_ORIGINS.split(",")]
        return []

    @property
    def algorithms(self) -> list[str]:
        if self.KEYCLOAK_ALGORITHMS:
            return [alg.strip() for alg in self.KEYCLOAK_ALGORITHMS.split(",")]
        return ["RS256"]

settings = Settings()