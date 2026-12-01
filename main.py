from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from routers import students

app = FastAPI()

app.include_router(students.router)

templates = Jinja2Templates(directory="templates")


@app.get("/")
async def home(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={}
    )

