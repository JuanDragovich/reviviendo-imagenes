import os
import logging
from datetime import datetime
from pathlib import Path

import replicate
from replicate.helpers import FileOutput
from replicate.exceptions import ReplicateError

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env")
logger = logging.getLogger(__name__)

VIDEO_OUTPUT_DIR = BACKEND_DIR / "temp"


class ReplicateService:
    def __init__(self):
        api_token = os.environ.get("REPLICATE_API_TOKEN")
        if api_token is None:
            # Modo simulado forzado, sin intentar conectarse a Replicate
            logger.warning("REPLICATE_API_TOKEN no configurado: modo simulado forzado")
            self.client = None  # o usar un cliente "mock" que nunca haga llamadas reales
        else:
            self.client = replicate.Client(api_token=api_token)    
    
    def generate_video_from_prompt(self, prompt: str) -> tuple[bytes, str]:
        if self.client is None:
            return self._read_mimic_video(), f"video_{datetime.now():%Y%m%d_%H%M%S_%f}.mp4"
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
                logger.warning("Replicate devolvió 402 (sin crédito): usando video simulado")
                video_bytes = self._read_mimic_video()
            else:
                logger.error("Error de Replicate con estado %s", e.status)
                raise

        if not video_bytes:
            raise ValueError("Video output was empty.")
        video_name = f"video_{datetime.now():%Y%m%d_%H%M%S_%f}.mp4"
        logger.info("Video generado: %s (%d bytes)", video_name, len(video_bytes))
        return video_bytes, video_name

    @staticmethod
    def _read_mimic_video() -> bytes:
        mimic_videos = sorted(VIDEO_OUTPUT_DIR.glob("*.mp4"))
        if not mimic_videos:
            raise FileNotFoundError(f"No local MP4 file found in {VIDEO_OUTPUT_DIR}.")
        return mimic_videos[0].read_bytes()