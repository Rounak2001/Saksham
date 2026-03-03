from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.models import User
from app.dependencies import get_current_user
from app.config import get_settings

router = APIRouter()
templates = Jinja2Templates(directory="templates")
settings = get_settings()

# Playlist data for all levels and weeks
PLAYLISTS_DATA = {
    "DYS": {},
    "Bhakti Vriksha Level 1": {
        1: "PLMDGoNaDriCw8sCTeSJMxlQkR0D1krqbr",
        2: "PLMDGoNaDriCxAJJvr_n-WhXewUa_u9-C1",
        3: "PLMDGoNaDriCxOKNOycsyHFKnNLaGkIqq5",
        4: "PLMDGoNaDriCw-QJVXZUhlnv--OG1uImYj",
        5: "PLMDGoNaDriCywkrysjDn-z9tVCmQsmKUz",
        6: "PLMDGoNaDriCwXhXY8hXaGLiTS8plCphBu",
        7: "PLMDGoNaDriCwxv-_xsg3Vr9U0ddt0WYvC",
        8: "PLMDGoNaDriCwbeP5WSgTjAerzVesBDQJu",
        9: "PLMDGoNaDriCy1IAxiFJQRVV-llr7stxM_",
        10: "PLMDGoNaDriCyzdS3c1VOVhYkwIAa9x1W6",
        11: "PLMDGoNaDriCw9E1uqk3vNvEF9bFCeu32W",
        12: "PLMDGoNaDriCxXrCiDxwydO8MU3QMmq1tE",
    },
    "Bhakti Vriksha Level 2": {
        1: "PLMDGoNaDriCw8sCTeSJMxlQkR0D1krqbr",
        2: "PLMDGoNaDriCxAJJvr_n-WhXewUa_u9-C1",
        3: "PLMDGoNaDriCxOKNOycsyHFKnNLaGkIqq5",
        4: "PLMDGoNaDriCw-QJVXZUhlnv--OG1uImYj",
        5: "PLMDGoNaDriCywkrysjDn-z9tVCmQsmKUz",
        6: "PLMDGoNaDriCwXhXY8hXaGLiTS8plCphBu",
        7: "PLMDGoNaDriCwxv-_xsg3Vr9U0ddt0WYvC",
        8: "PLMDGoNaDriCwbeP5WSgTjAerzVesBDQJu",
        9: "PLMDGoNaDriCy1IAxiFJQRVV-llr7stxM_",
        10: "PLMDGoNaDriCyzdS3c1VOVhYkwIAa9x1W6",
        11: "PLMDGoNaDriCw9E1uqk3vNvEF9bFCeu32W",
        12: "PLMDGoNaDriCxXrCiDxwydO8MU3QMmq1tE",
    },
    "Bhakti Vriksha Level 3": {
        1: "PLMDGoNaDriCw8sCTeSJMxlQkR0D1krqbr",
        2: "PLMDGoNaDriCxAJJvr_n-WhXewUa_u9-C1",
        3: "PLMDGoNaDriCxOKNOycsyHFKnNLaGkIqq5",
        4: "PLMDGoNaDriCw-QJVXZUhlnv--OG1uImYj",
        5: "PLMDGoNaDriCywkrysjDn-z9tVCmQsmKUz",
        6: "PLMDGoNaDriCwXhXY8hXaGLiTS8plCphBu",
        7: "PLMDGoNaDriCwxv-_xsg3Vr9U0ddt0WYvC",
        8: "PLMDGoNaDriCwbeP5WSgTjAerzVesBDQJu",
        9: "PLMDGoNaDriCy1IAxiFJQRVV-llr7stxM_",
        10: "PLMDGoNaDriCyzdS3c1VOVhYkwIAa9x1W6",
        11: "PLMDGoNaDriCw9E1uqk3vNvEF9bFCeu32W",
        12: "PLMDGoNaDriCxXrCiDxwydO8MU3QMmq1tE",
    },
    "Bhakti Vriksha Level 4": {},
}


@router.get("/books", response_class=HTMLResponse)
async def books(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("books.html", {"request": request, "user": user})


@router.get("/books/{book_name}/{language}", response_class=HTMLResponse)
async def read_book(
    request: Request, book_name: str, language: str, user: User = Depends(get_current_user)
):
    return templates.TemplateResponse(
        "read_book.html",
        {"request": request, "book_name": book_name, "language": language, "user": user},
    )


@router.get("/audio", response_class=HTMLResponse)
async def audio(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("audio.html", {"request": request, "user": user})


@router.get("/lectures", response_class=HTMLResponse)
async def lectures(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(
        "lectures.html", {"request": request, "user": user, "levels": settings.DEVOTEE_LEVELS}
    )


@router.get("/lectures/{level}", response_class=HTMLResponse)
async def lectures_by_level(request: Request, level: str, user: User = Depends(get_current_user)):
    weeks = list(range(1, 13))
    return templates.TemplateResponse(
        "lectures_level.html",
        {"request": request, "user": user, "level": level, "weeks": weeks},
    )


@router.get("/lectures/{level}/{week}", response_class=HTMLResponse)
async def lectures_week(
    request: Request, level: str, week: int, user: User = Depends(get_current_user)
):
    playlist_id = PLAYLISTS_DATA.get(level, {}).get(week)
    return templates.TemplateResponse(
        "lectures_week.html",
        {"request": request, "user": user, "level": level, "week": week, "playlist_id": playlist_id},
    )


@router.get("/video", response_class=HTMLResponse)
async def video(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("video.html", {"request": request, "user": user})


@router.get("/gallery", response_class=HTMLResponse)
async def gallery(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("gallery.html", {"request": request, "user": user})
