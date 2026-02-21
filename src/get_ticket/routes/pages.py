from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from get_ticket.crud.user import get_user_by_id
from get_ticket.database import async_session

templates = Jinja2Templates(directory="src/get_ticket/templates")

router = APIRouter(tags=["pages"])


async def _get_user(request: Request):
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    async with async_session() as db:
        return await get_user_by_id(db, user_id)


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    user = await _get_user(request)
    if user:
        return RedirectResponse("/dashboard")
    return RedirectResponse("/login")


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    user = await _get_user(request)
    return templates.TemplateResponse(request, "login.html", {"user": user})


@router.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    user = await _get_user(request)
    return templates.TemplateResponse(request, "register.html", {"user": user})


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    user = await _get_user(request)
    if not user:
        return RedirectResponse("/login")
    return templates.TemplateResponse(request, "dashboard.html", {"user": user})


@router.get("/events/new", response_class=HTMLResponse)
async def new_event_page(request: Request):
    user = await _get_user(request)
    if not user:
        return RedirectResponse("/login")
    return templates.TemplateResponse(request, "event_form.html", {"user": user})
