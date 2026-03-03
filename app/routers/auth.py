from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models import User, PasswordResetToken
from app.services.auth_service import (
    hash_password,
    verify_password,
    needs_password_upgrade,
    generate_reset_token,
)
from app.config import get_settings

router = APIRouter()
templates = Jinja2Templates(directory="templates")
settings = get_settings()


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "error": None})


@router.post("/login", response_class=HTMLResponse)
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == email).first()

    if user and verify_password(password, user.password_hash):
        # Auto-upgrade legacy SHA-256 hash to bcrypt
        if needs_password_upgrade(user.password_hash):
            user.password_hash = hash_password(password)
            db.commit()

        request.session["user_email"] = user.email
        request.session["user_name"] = user.name
        request.session["devotee_level"] = user.devotee_level
        return RedirectResponse(url="/", status_code=303)
    else:
        return templates.TemplateResponse(
            "login.html", {"request": request, "error": "Invalid email or password"}
        )


@router.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse(
        "register.html", {"request": request, "error": None, "levels": settings.DEVOTEE_LEVELS}
    )


@router.post("/register", response_class=HTMLResponse)
async def register(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    devotee_level: str = Form(...),
    facilitator_name: str = Form(""),
    phone: str = Form(""),
    db: Session = Depends(get_db),
):
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        return templates.TemplateResponse(
            "register.html",
            {"request": request, "error": "Email already registered", "levels": settings.DEVOTEE_LEVELS},
        )

    user = User(
        email=email,
        password_hash=hash_password(password),
        name=name,
        phone=phone,
        devotee_level=devotee_level,
        facilitator_name=facilitator_name,
        registered_at=datetime.utcnow(),
    )
    db.add(user)
    db.commit()
    return RedirectResponse(url="/login", status_code=303)


@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=303)


@router.get("/forgot_password", response_class=HTMLResponse)
async def forgot_password_page(request: Request):
    return templates.TemplateResponse(
        "forgot_password.html", {"request": request, "error": None, "success": False, "reset_link": None}
    )


@router.post("/forgot_password", response_class=HTMLResponse)
async def forgot_password(
    request: Request,
    email: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == email).first()

    if user:
        token = generate_reset_token()
        reset_token = PasswordResetToken(
            user_id=user.id,
            token=token,
            created_at=datetime.utcnow(),
        )
        db.add(reset_token)
        db.commit()

        reset_link = str(request.url_for("reset_password_page", token=token))
        return templates.TemplateResponse(
            "forgot_password.html",
            {"request": request, "success": True, "reset_link": reset_link, "error": None},
        )
    else:
        return templates.TemplateResponse(
            "forgot_password.html",
            {"request": request, "error": "Email not found", "success": False, "reset_link": None},
        )


@router.get("/reset_password/{token}", response_class=HTMLResponse, name="reset_password_page")
async def reset_password_page(request: Request, token: str, db: Session = Depends(get_db)):
    reset_token = (
        db.query(PasswordResetToken)
        .filter(PasswordResetToken.token == token, PasswordResetToken.used == False)
        .first()
    )
    if not reset_token:
        return HTMLResponse("Invalid or expired token", status_code=400)

    return templates.TemplateResponse("reset_password.html", {"request": request, "token": token})


@router.post("/reset_password/{token}", response_class=HTMLResponse)
async def reset_password(
    request: Request,
    token: str,
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    reset_token = (
        db.query(PasswordResetToken)
        .filter(PasswordResetToken.token == token, PasswordResetToken.used == False)
        .first()
    )
    if not reset_token:
        return HTMLResponse("Invalid or expired token", status_code=400)

    user = db.query(User).filter(User.id == reset_token.user_id).first()
    if user:
        user.password_hash = hash_password(password)
        reset_token.used = True
        db.commit()

    return RedirectResponse(url="/login", status_code=303)
