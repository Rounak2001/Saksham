from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import RedirectResponse, HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models import User, SadhnaRecord
from app.dependencies import get_current_user
from app.services.sadhna_service import get_user_records, get_user_stats, get_sadhna_calendar_data
from app.services.excel_service import generate_sadhna_excel

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/sadhna", response_class=HTMLResponse)
async def sadhna_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("sadhna.html", {"request": request, "user": user})


@router.post("/sadhna")
async def submit_sadhna(
    request: Request,
    sadhna_date: str = Form(""),
    prev_sleep: str = Form(""),
    wake_up: str = Form(""),
    rounds: int = Form(0),
    chant_end: str = Form(""),
    chant_duration: int = Form(0),
    rest_duration: int = Form(0),
    hearing_topic: str = Form(""),
    hearing_duration: int = Form(0),
    reading_topic: str = Form(""),
    reading_duration: int = Form(0),
    seva_detail: str = Form(""),
    seva_duration: int = Form(0),
    comments: str = Form(""),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    date = sadhna_date if sadhna_date else datetime.now().strftime("%Y-%m-%d")

    record = SadhnaRecord(
        user_id=user.id,
        date=date,
        name=user.name,
        prev_sleep=prev_sleep,
        wake_up=wake_up,
        rounds=rounds,
        chant_end=chant_end,
        chant_duration=chant_duration,
        rest_duration=rest_duration,
        hearing_topic=hearing_topic,
        hearing_duration=hearing_duration,
        reading_topic=reading_topic,
        reading_duration=reading_duration,
        seva_detail=seva_detail,
        seva_duration=seva_duration,
        comments=comments,
        submitted_at=datetime.utcnow(),
    )
    db.add(record)
    db.commit()

    return {"status": "success", "message": "Sadhna report submitted successfully!"}


@router.get("/view_reports", response_class=HTMLResponse)
async def view_reports(
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    records = get_user_records(db, user.id)
    # Convert to dict format that templates expect
    records_data = []
    for r in records:
        records_data.append({
            "date": r.date,
            "name": r.name,
            "Previous_Night_Sleep_Time": r.prev_sleep,
            "Wake_Up_Time": r.wake_up,
            "Chanting_Rounds": str(r.rounds or 0),
            "Chanting_End_Time": r.chant_end,
            "Chanting_Duration_Min": str(r.chant_duration or 0),
            "Day_Rest_Duration_Min": str(r.rest_duration or 0),
            "Hearing_Topic": r.hearing_topic,
            "Hearing_Duration_Min": str(r.hearing_duration or 0),
            "Reading_Topic": r.reading_topic,
            "Reading_Duration_Min": str(r.reading_duration or 0),
            "Seva_Detail": r.seva_detail,
            "Seva_Duration_Min": str(r.seva_duration or 0),
            "Comments": r.comments,
            "Submitted_At": r.submitted_at.strftime("%Y-%m-%d %H:%M:%S") if r.submitted_at else "",
        })
    return templates.TemplateResponse(
        "view_reports.html", {"request": request, "records": records_data, "user": user}
    )


@router.get("/sadhna_dashboard", response_class=HTMLResponse)
async def sadhna_dashboard(
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    records = get_user_records(db, user.id)
    stats = get_user_stats(records)

    # Convert records in stats to dict format
    stats_records = []
    for r in stats["records"]:
        stats_records.append({
            "date": r.date,
            "Chanting_Rounds": str(r.rounds or 0),
            "Chanting_Duration_Min": str(r.chant_duration or 0),
            "Reading_Duration_Min": str(r.reading_duration or 0),
            "Hearing_Duration_Min": str(r.hearing_duration or 0),
            "Wake_Up_Time": r.wake_up,
        })
    stats["records"] = stats_records

    return templates.TemplateResponse(
        "sadhna_dashboard.html", {"request": request, "user": user, "stats": stats}
    )


@router.get("/sadhna_calendar", response_class=HTMLResponse)
async def sadhna_calendar(
    request: Request,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    records = get_user_records(db, user.id)
    sadhna_data = get_sadhna_calendar_data(records)
    return templates.TemplateResponse(
        "sadhna_calendar.html", {"request": request, "user": user, "sadhna_data": sadhna_data}
    )


@router.get("/export_sadhna_excel")
async def export_sadhna_excel(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    records = get_user_records(db, user.id)
    output = generate_sadhna_excel(user.name, user.devotee_level, records)
    filename = f"Sadhna_Report_{user.name}_{datetime.now().strftime('%Y%m%d')}.xlsx"

    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
