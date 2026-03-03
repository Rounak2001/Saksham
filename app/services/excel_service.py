from io import BytesIO
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from app.models import SadhnaRecord


def generate_sadhna_excel(user_name: str, devotee_level: str, records: list[SadhnaRecord]) -> BytesIO:
    """Generate a styled Excel report for a user's sadhna records."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Sadhna Report"

    # Header styling
    header_fill = PatternFill(start_color="FF6B35", end_color="FF6B35", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    # Title
    ws.merge_cells("A1:F1")
    title_cell = ws["A1"]
    title_cell.value = f"🙏 {user_name}'s Sadhna Report"
    title_cell.font = Font(bold=True, size=16, color="FF6B35")
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 30

    # Devotee info
    ws["A2"] = "Devotee Level:"
    ws["B2"] = devotee_level
    ws["A3"] = "Total Days Reported:"
    ws["B3"] = len(records)

    # Headers
    headers = [
        "Date", "Rounds", "Chanting Duration (min)", "Reading Duration (min)",
        "Hearing Duration (min)", "Seva Duration (min)", "Wake Up Time", "Sleep Time",
    ]

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=5, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border

    # Data rows
    for row_idx, record in enumerate(records, 6):
        data = [
            record.date or "",
            record.rounds or 0,
            record.chant_duration or 0,
            record.reading_duration or 0,
            record.hearing_duration or 0,
            record.seva_duration or 0,
            record.wake_up or "",
            record.prev_sleep or "",
        ]

        for col_idx, value in enumerate(data, 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            cell.value = value
            cell.border = border
            cell.alignment = Alignment(horizontal="center", vertical="center")

            if row_idx % 2 == 0:
                cell.fill = PatternFill(start_color="F0F0F0", end_color="F0F0F0", fill_type="solid")

    # Summary statistics
    summary_row = len(records) + 7
    ws.merge_cells(f"A{summary_row}:H{summary_row}")
    summary_cell = ws[f"A{summary_row}"]
    summary_cell.value = "📊 Summary Statistics"
    summary_cell.font = Font(bold=True, size=14, color="667eea")
    summary_cell.alignment = Alignment(horizontal="center")

    total_rounds = sum(r.rounds or 0 for r in records)
    total_reading = sum(r.reading_duration or 0 for r in records)
    total_hearing = sum(r.hearing_duration or 0 for r in records)
    avg_rounds = round(total_rounds / len(records), 1) if records else 0

    stats = [
        ["Total Rounds Chanted:", total_rounds],
        ["Average Rounds/Day:", avg_rounds],
        ["Total Reading Time (hours):", round(total_reading / 60, 1)],
        ["Total Hearing Time (hours):", round(total_hearing / 60, 1)],
    ]

    for idx, (label, value) in enumerate(stats, summary_row + 1):
        ws[f"A{idx}"] = label
        ws[f"B{idx}"] = value
        ws[f"A{idx}"].font = Font(bold=True)

    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except Exception:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

    # Save to BytesIO
    output = BytesIO()
    wb.save(output)
    output.seek(0)
    return output
