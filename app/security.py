import jwt
from fastapi.security import (
    OAuth2PasswordBearer)
from fastapi import HTTPException, Security
from .config import config
from .models import User

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="api/token"
)


def get_current_user(
    token: str = Security(
      oauth2_scheme)
) -> User:
    try:
        payload = jwt.decode(
            token, config.SECRET_KEY,
            algorithms=[config.ALGORITHM]
        )
        user = User(**payload)
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Token inválido"
        )
    return user
