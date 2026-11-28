from app.services.replicate_service import ReplicateService
import webbrowser

def main():
    prompt = input("Introduce el prompt para generar el video: ")
    replicate_service = ReplicateService()
    # Example usage of the ReplicateService methods
    generated_video_url = replicate_service.generate_video_from_prompt(prompt)
    video_url = generated_video_url.url
    print(video_url)
    webbrowser.open(video_url)


if __name__ == "__main__":
    main()
