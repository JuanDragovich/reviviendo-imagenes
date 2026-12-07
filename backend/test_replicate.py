from app.services.replicate_service import ReplicateService
import webbrowser

def main():
    prompt = input("Introduce el prompt para generar el video: ")
    replicate_service = ReplicateService()
    video_path = replicate_service.generate_video_from_prompt(prompt)
    print(f"Video descargado en: {video_path}")
    webbrowser.open(video_path.as_uri())


if __name__ == "__main__":
    main()
