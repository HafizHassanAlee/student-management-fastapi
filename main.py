from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from routers import router as app_router
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()

app.include_router(app_router)



templates = Jinja2Templates(directory="templates")


@app.get("/")
async def home(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={}
    )

@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return templates.TemplateResponse(
            request=request,
            name="404.html",
            context={"path": request.url.path},
            status_code=404,
        )
    return HTMLResponse(content=str(exc.detail), status_code=exc.status_code)

