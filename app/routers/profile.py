from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.dependencies import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/profile", response_class=HTMLResponse)
async def profile(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("profile.html", {"request": request, "user": user})


@router.get("/my_team", response_class=HTMLResponse)
async def my_team(
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    team_members = (
        db.query(User)
        .filter(User.facilitator_name.ilike(f"%{user.name}%"))
        .filter(User.id != user.id)
        .all()
    )

    # Convert to dict format for template backward compatibility
    team_data = []
    for m in team_members:
        team_data.append({
            "name": m.name,
            "email": m.email,
            "devotee_level": m.devotee_level,
            "facilitator_name": m.facilitator_name,
            "created_at": m.registered_at.strftime("%Y-%m-%d %H:%M:%S") if m.registered_at else "",
        })

    return templates.TemplateResponse(
        "my_team.html", {"request": request, "user": user, "team_members": team_data}
    )


@router.get("/level_requirements", response_class=HTMLResponse)
async def level_requirements(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(
        "level_requirements.html", {"request": request, "user": user}
    )
