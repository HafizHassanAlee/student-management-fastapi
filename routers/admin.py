from fastapi import Request, APIRouter
from fastapi.templating import Jinja2Templates

router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)
templates = Jinja2Templates(directory="templates")

@router.get("/login")
async def adminlogin(request : Request):
    return templates.TemplateResponse(
        request=request,
        name="admin_login.html",
        context={},
    )