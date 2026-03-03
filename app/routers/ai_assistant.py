from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.models import User
from app.dependencies import get_current_user
from app.services.ai_service import get_ai_response

router = APIRouter()
templates = Jinja2Templates(directory="templates")


class ChatRequest(BaseModel):
    message: str
    history: list[dict] = []


@router.get("/ai_assistant", response_class=HTMLResponse)
async def ai_assistant_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse("ai_assistant.html", {"request": request, "user": user})


@router.post("/api/ai_chat")
async def ai_chat(request: Request, chat: ChatRequest, user: User = Depends(get_current_user)):
    if not chat.message:
        return {"error": "No message provided"}, 400

    ai_response = await get_ai_response(chat.message, chat.history)

    return {"response": ai_response, "status": "success"}
