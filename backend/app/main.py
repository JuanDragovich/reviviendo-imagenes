from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Reviviendo Imágenes")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#app.mount("/temp", StaticFiles(directory="beckedn/temp"), name="static")

@app.get("/")
def root():
    return {"message": "Welcome to the Reviviendo Imágenes API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}    