from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta, timezone
from .config import get_settings
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
settings = get_settings()
def hash_password(p: str) -> str:
    return pwd_context.hash(p)
def verify_password(p: str, h: str) -> bool:
    return pwd_context.verify(p, h)
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.jwt_expire_minutes))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.jwt_algorithm)
