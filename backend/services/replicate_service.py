import os
import replicate
from dotenv import load_dotenv

load_dotenv("backend/.env")

class ReplicateService:

    def __init__(self):
        self.client = replicate.Client(api_token=os.environ.get("REPLICATE_API_TOKEN"))

    def generate_video_from_prompt(self, prompt):
        # Example usage of the Replicate API to generate a video from a prompt
        model = self.client.models.get("minimax/video-01")
        output = model.predict(prompt=prompt)
        return output   
    