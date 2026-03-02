# app/api/routes.py

from fastapi import APIRouter, UploadFile
from fastapi.responses import JSONResponse
import shutil
from app.services.video_service import extract_frames
from app.services.scoring_service import analyze_frames

router = APIRouter()

@router.post("/analyze")
async def analyze_video(file: UploadFile):

    with open("temp.mp4", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    frames = extract_frames("temp.mp4")

    result = analyze_frames(frames)

    return JSONResponse(content=result)