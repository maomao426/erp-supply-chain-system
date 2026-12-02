from datetime import datetime, timedelta, timezone
import os

from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext


# =========================================================
# JWT 閰嶇疆
# =========================================================

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "ERP_SYSTEM_DEV_SECRET_KEY_CHANGE_IN_PRODUCTION_2026"
)

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
)


# =========================================================
# 瀵嗙爜鍔犲瘑
# =========================================================

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
)


def hash_password(password: str) -> str:
    """
    瀵圭敤鎴峰瘑鐮佽繘琛屽搱甯屻€?
    鏁版嵁搴撲腑鍙繚瀛樺搱甯屽€硷紝缁濅笉淇濆瓨鏄庢枃瀵嗙爜銆?
    """
    return pwd_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    """
    楠岃瘉鏄庢枃瀵嗙爜鍜屾暟鎹簱涓殑瀵嗙爜鍝堝笇鏄惁鍖归厤銆?
    """
    return pwd_context.verify(
        plain_password,
        hashed_password,
    )


# =========================================================
# OAuth2
# =========================================================

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)


# =========================================================
# JWT
# =========================================================

def create_access_token(
    data: dict,
    expires_delta: timedelta | None = None,
) -> str:
    """
    鍒涘缓 JWT access token銆?
    """

    to_encode = data.copy()

    if expires_delta is None:
        expires_delta = timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

    expire = datetime.now(timezone.utc) + expires_delta

    to_encode.update(
        {
            "exp": expire,
        }
    )

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    return encoded_jwt


def decode_access_token(token: str) -> dict:
    """
    瑙ｆ瀽骞堕獙璇?JWT銆?
    """

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )

        return payload

    except JWTError:
        return {}


def get_token_payload(token: str) -> dict:
    """
    鑾峰彇 JWT payload銆?
    """

    payload = decode_access_token(token)

    if not payload:
        return {}

    return payload
