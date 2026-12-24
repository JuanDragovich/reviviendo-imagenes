import os
from datetime import datetime
from pathlib import Path

import replicate
from replicate.helpers import FileOutput
from replicate.exceptions import ReplicateError

from dotenv import load_dotenv
load_dotenv("backend/.env")

VIDEO_OUTPUT_DIR = Path(__file__).resolve().parents[2] / "temp"


class ReplicateService:
    def __init__(self):
        self.client = replicate.Client(api_token=os.environ.get("REPLICATE_API_TOKEN"))
    
    def generate_video_from_prompt(self, prompt: str) -> tuple[bytes, str]:
        try:
            model = self.client.models.get("minimax/video-01")
            output = self.client.run(model, input={"prompt": prompt})

            if isinstance(output, list) and not output:
                video_bytes = self._read_mimic_video()
            else:
                video_output = output[0] if isinstance(output, list) else output
                if not isinstance(video_output, FileOutput):
                    raise TypeError("Replicate returned an unexpected video output.")
                video_bytes = video_output.read()

        except ReplicateError as e:
            if e.status == 402:
                video_bytes = self._read_mimic_video()
            else:
                raise

        if not video_bytes:
            raise ValueError("Video output was empty.")
        video_name = f"video_{datetime.now():%Y%m%d_%H%M%S_%f}.mp4"
        return video_bytes, video_name

    @staticmethod
    def _read_mimic_video() -> bytes:
        mimic_videos = sorted(VIDEO_OUTPUT_DIR.glob("*.mp4"))
        if not mimic_videos:
            raise FileNotFoundError(f"No local MP4 file found in {VIDEO_OUTPUT_DIR}.")
        return mimic_videos[0].read_bytes()