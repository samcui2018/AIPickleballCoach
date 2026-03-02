from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.api.routes import router as api_router
from app.api.stripe_routes import router as stripe_router

app = FastAPI()
templates = Jinja2Templates(directory="templates")

app.include_router(api_router)
app.include_router(stripe_router)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})