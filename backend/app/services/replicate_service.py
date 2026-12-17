import os
from datetime import datetime
from pathlib import Path

import replicate
from replicate.helpers import FileOutput
from replicate.exceptions import ReplicateError

from dotenv import load_dotenv
load_dotenv("backend/.env")

import requests
SIMULATED_VIDEO_URL = "https://replicate.delivery/xezq/bzpzTKcx3k4JE1fUY4rT0cHlNf928ytwKFbomMEFCAiisloXA/tmpcgfvti4w.mp4"

VIDEO_OUTPUT_DIR = Path(__file__).resolve().parents[2] / "temp"


class ReplicateService:
    def __init__(self):
        self.client = replicate.Client(api_token=os.environ.get("REPLICATE_API_TOKEN"))
    
    def generate_video_from_prompt(self, prompt: str) -> Path:
        try:
            model = self.client.models.get("minimax/video-01")
            output = self.client.run(model, input={"prompt": prompt})

            if isinstance(output, list):
                if not output:
                    raise ValueError("Replicate returned no video.")
                video_output = output[0]
            else:
                video_output = output

            if not isinstance(video_output, FileOutput):
                raise TypeError("Replicate returned an unexpected video output.")
            chunks = video_output

        except ReplicateError as e:
            if e.status == 402:
                response = requests.get(SIMULATED_VIDEO_URL, timeout=60)
                response.raise_for_status()
                chunks = response.iter_content(chunk_size=8192)
            else:
                raise
        VIDEO_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        video_path = VIDEO_OUTPUT_DIR / f"video_{datetime.now():%Y%m%d_%H%M%S_%f}.mp4"
        download_complete = False
        file_created = False
        try:
            with video_path.open("xb") as video_file:
                file_created = True
                bytes_written = 0
                for chunk in chunks:
                    if chunk:
                        video_file.write(chunk)
                        bytes_written += len(chunk)

            if bytes_written == 0:
                raise ValueError("Replicate returned an empty video.")
            download_complete = True
        finally:
            if file_created and not download_complete:
                video_path.unlink(missing_ok=True)

        return video_path