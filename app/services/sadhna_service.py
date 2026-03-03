from sqlalchemy.orm import Session
from app.models import SadhnaRecord


def get_user_records(db: Session, user_id: int) -> list[SadhnaRecord]:
    """Get all sadhna records for a user, ordered by date descending."""
    return (
        db.query(SadhnaRecord)
        .filter(SadhnaRecord.user_id == user_id)
        .order_by(SadhnaRecord.date.desc())
        .all()
    )


def get_user_stats(records: list[SadhnaRecord]) -> dict:
    """Calculate sadhna statistics from records."""
    total_days = len(records)
    total_rounds = sum(r.rounds or 0 for r in records)
    avg_rounds = round(total_rounds / total_days, 1) if total_days > 0 else 0
    total_reading = sum(r.reading_duration or 0 for r in records)
    total_hearing = sum(r.hearing_duration or 0 for r in records)

    return {
        "total_days": total_days,
        "total_rounds": total_rounds,
        "avg_rounds": avg_rounds,
        "total_reading": total_reading,
        "total_hearing": total_hearing,
        "records": records[:10],  # Last 10 records for dashboard
    }


def get_sadhna_calendar_data(records: list[SadhnaRecord]) -> dict:
    """Organize sadhna records by date for calendar view."""
    sadhna_data = {}
    for r in records:
        sadhna_data[r.date] = {
            "rounds": str(r.rounds or 0),
            "chant_duration": str(r.chant_duration or 0),
            "reading_duration": str(r.reading_duration or 0),
            "hearing_duration": str(r.hearing_duration or 0),
            "wake_up": r.wake_up or "",
            "prev_sleep": r.prev_sleep or "",
            "comments": r.comments or "",
        }
    return sadhna_data
