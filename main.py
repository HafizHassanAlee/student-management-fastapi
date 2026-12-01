from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()


templates = Jinja2Templates(directory="templates")




@app.get("/")
async def home(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={}
    )


@app.get("/login")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={},
    )