import token

from fastapi import FastAPI, UploadFile, File, HTTPException, Depends, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel
from app.config import TEMP_DIR

import os

from app.services.replicate_service import ReplicateService
from app.services.supabase_service import SupabaseService

replicate_service = ReplicateService()
supabase_service = SupabaseService()
security = HTTPBearer()


app = FastAPI(title="Reviviendo Imágenes")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        user = supabase_service.get_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")       
    if not user:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return user

app.mount("/temp", StaticFiles(directory=TEMP_DIR), name="temp")

@app.get("/")
def root():
    return {"message": "Welcome to the Reviviendo Imágenes API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}    

class VideoRequest(BaseModel):
    prompt: str

@app.post("/generate-video")
def generate_video(
    request: VideoRequest,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    current_user=Depends(get_current_user),
):
    video_bytes, video_name = replicate_service.generate_video_from_prompt(request.prompt)
    video_path = f"{current_user.id}/videos/{video_name}"
    video_url = supabase_service.upload_file(
        video_path,
        video_bytes,
        "video/mp4",
        credentials.credentials,
    )
    return {"video_url": video_url}