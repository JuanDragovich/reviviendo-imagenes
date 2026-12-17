from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from app.services.replicate_service import ReplicateService


import os

app = FastAPI(title="Reviviendo Imágenes")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("./backend/temp", exist_ok=True)
app.mount("/temp", StaticFiles(directory="./backend/temp"), name="temp")

@app.get("/")
def root():
    return {"message": "Welcome to the Reviviendo Imágenes API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}    

class VideoRequest(BaseModel):
    prompt: str

@app.post("/generate-video")
def generate_video(request: VideoRequest):
    replicate_service = ReplicateService()
    video_path = replicate_service.generate_video_from_prompt(request.prompt)
    return {"video_url": f"/temp/{video_path.name}"}