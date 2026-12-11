from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.models import Cart, User
from app.schemas import Register, Token, UserRead
from app.security import CurrentUser, DB, hasher, issue_token, password_matches

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserRead, status_code=201)
def register(data: Register, db: DB):
    user = User(name=data.name, email=data.email.lower(), password_hash=hasher.hash(data.password))
    db.add(user)
    try:
        db.flush()
        db.add(Cart(user_id=user.id))
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "email_exists")
    return user

@router.post("/login", response_model=Token)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DB, request: Request, response: Response):
    user = db.scalar(select(User).where(User.email == form.username.strip().lower()))
    if not password_matches(user, form.password):
        raise HTTPException(401, "bad_credentials", headers={"WWW-Authenticate": "Bearer"})
    access_token = issue_token(user)
    response.set_cookie("kids_admin_session", access_token if user.role == "admin" else "",
                        httponly=True, secure=request.url.scheme == "https", samesite="strict",
                        max_age=7200 if user.role == "admin" else 0, path="/admin")
    return Token(access_token=access_token)

@router.post("/logout", status_code=204)
def logout(response: Response):
    response.delete_cookie("kids_admin_session", path="/admin")

@router.get("/me", response_model=UserRead)
def profile(user: CurrentUser):
    return user
