from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from app.config import get_settings
from app.database import create_tables
from app.data.vaishnava_calendar_2026 import get_upcoming_events

# Import routers
from app.routers import auth, sadhna, content, profile, calendar_events, ai_assistant

settings = get_settings()


def create_app() -> FastAPI:
    """Application factory."""
    app = FastAPI(
        title="Saksham - ISKCON Devotee App",
        description="A spiritual practice tracker for ISKCON devotees",
        version="2.0.0",
    )

    # --- Middleware ---
    app.add_middleware(
        SessionMiddleware,
        secret_key=settings.SECRET_KEY,
        session_cookie="saksham_session",
        max_age=86400 * 7,  # 7 days
    )

    # --- Static files ---
    app.mount("/static", StaticFiles(directory="static"), name="static")

    # --- Create database tables ---
    create_tables()

    # --- Include routers ---
    app.include_router(auth.router, tags=["Authentication"])
    app.include_router(sadhna.router, tags=["Sadhna"])
    app.include_router(content.router, tags=["Content"])
    app.include_router(profile.router, tags=["Profile"])
    app.include_router(calendar_events.router, tags=["Calendar"])
    app.include_router(ai_assistant.router, tags=["AI Assistant"])

    # --- Home page route ---
    templates = Jinja2Templates(directory="templates")

    @app.get("/")
    async def index(request: Request):
        user_email = request.session.get("user_email")
        if not user_email:
            return RedirectResponse(url="/login", status_code=303)

        from app.database import SessionLocal
        from app.models import User, SadhnaRecord
        from datetime import date, timedelta

        db = SessionLocal()
        try:
            user = db.query(User).filter(User.email == user_email).first()
            if not user:
                request.session.clear()
                return RedirectResponse(url="/login", status_code=303)

            upcoming_events = get_upcoming_events(days_ahead=2)

            # Build 7-day tracker data
            today = date.today()
            week_days = [(today - timedelta(days=i)) for i in range(6, -1, -1)]  # Mon → Today
            date_strings = {d.strftime("%Y-%m-%d") for d in week_days}

            records_map = {}
            records = (
                db.query(SadhnaRecord)
                .filter(SadhnaRecord.user_id == user.id, SadhnaRecord.date.in_(date_strings))
                .all()
            )
            for r in records:
                records_map[r.date] = r.rounds or 0

            tracker_days = []
            for d in week_days:
                ds = d.strftime("%Y-%m-%d")
                tracker_days.append({
                    "label": d.strftime("%a"),
                    "date": ds,
                    "is_today": d == today,
                    "done": ds in records_map,
                    "rounds": records_map.get(ds, 0),
                })

            week_total_rounds = sum(r["rounds"] for r in tracker_days)
            days_done = sum(1 for r in tracker_days if r["done"])

            return templates.TemplateResponse(
                "index.html",
                {
                    "request": request,
                    "user": user,
                    "upcoming_events": upcoming_events,
                    "tracker_days": tracker_days,
                    "week_total_rounds": week_total_rounds,
                    "days_done": days_done,
                },
            )
        finally:
            db.close()

    return app


# Create the app instance
app = create_app()
