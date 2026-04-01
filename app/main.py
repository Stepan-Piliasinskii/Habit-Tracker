from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.api.routers import habits
from app.repositories.models.base import Base
from app.repositories.db import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Habit Tracker")
app.include_router(habits.router)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")
