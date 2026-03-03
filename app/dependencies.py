from fastapi import Depends, Request, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User


def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
    """
    Dependency: gets the currently logged-in user from the session cookie.
    Raises a redirect to /login if not authenticated.
    """
    user_email = request.session.get("user_email")
    if not user_email:
        raise HTTPException(status_code=303, headers={"Location": "/login"})

    user = db.query(User).filter(User.email == user_email).first()
    if not user:
        request.session.clear()
        raise HTTPException(status_code=303, headers={"Location": "/login"})

    return user
