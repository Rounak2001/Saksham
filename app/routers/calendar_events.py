from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.models import User
from app.dependencies import get_current_user
from app.data.vaishnava_calendar_2026 import get_upcoming_events, get_all_events

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/vaishnava_calendar", response_class=HTMLResponse)
async def vaishnava_calendar(request: Request, user: User = Depends(get_current_user)):
    events = get_all_events()
    upcoming_events = get_upcoming_events(days_ahead=7)

    return templates.TemplateResponse(
        "vaishnava_calendar.html",
        {"request": request, "user": user, "events": events, "upcoming_events": upcoming_events},
    )
