import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import DATA, db_session
from app.models import User

def load_key():
    configured = os.getenv("KIDS_JWT_SECRET")
    if configured:
        if len(configured) < 32:
            raise RuntimeError("KIDS_JWT_SECRET must contain at least 32 characters")
        return configured
    path = DATA / "jwt.key"
    try:
        with path.open("x", encoding="ascii") as output:
            value = secrets.token_hex(48)
            output.write(value)
            return value
    except FileExistsError:
        return path.read_text(encoding="ascii").strip()

KEY = load_key()
hasher = PasswordHasher()
dummy_hash = hasher.hash(secrets.token_hex(32))
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")
DB = Annotated[Session, Depends(db_session)]

def issue_token(user):
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": str(user.id), "iat": now, "exp": now + timedelta(hours=2)}, KEY, algorithm="HS256")

def password_matches(user, password):
    try:
        return hasher.verify(user.password_hash if user else dummy_hash, password) and user is not None
    except VerificationError:
        return False

def require_user(db: DB, token: Annotated[str, Depends(oauth2)]):
    try:
        payload = jwt.decode(token, KEY, algorithms=["HS256"], options={"require": ["exp", "sub"]})
        user = db.get(User, int(payload["sub"]))
    except (jwt.InvalidTokenError, ValueError):
        user = None
    if not user:
        raise HTTPException(401, "invalid_token", headers={"WWW-Authenticate": "Bearer"})
    return user

CurrentUser = Annotated[User, Depends(require_user)]

def require_admin(user: CurrentUser):
    if user.role != "admin":
        raise HTTPException(403, "admin_required")
    return user

Admin = Annotated[User, Depends(require_admin)]
