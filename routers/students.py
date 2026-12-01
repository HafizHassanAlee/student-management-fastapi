from fastapi import APIRouter,Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")

@router.get("/login")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={},
    )