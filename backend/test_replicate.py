from app.services.replicate_service import ReplicateService

def main():
    prompt = input("Introduce el prompt para generar el video: ")
    replicate_service = ReplicateService()
    video_bytes, video_name = replicate_service.generate_video_from_prompt(prompt)
    print(f"Video generado: {video_name} ({len(video_bytes)} bytes)")


if __name__ == "__main__":
    main()
