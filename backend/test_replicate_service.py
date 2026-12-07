import tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock, patch

from replicate.helpers import FileOutput

from app.services.replicate_service import ReplicateService


class ReplicateServiceTests(TestCase):
    def test_saves_video_output_to_generated_videos(self):
        client = Mock()
        client.models.get.return_value = "minimax/video-01"
        client.run.return_value = [FileOutput("https://example.test/video.mp4", client)]

        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir)
            with (
                patch("app.services.replicate_service.replicate.Client", return_value=client),
                patch("app.services.replicate_service.VIDEO_OUTPUT_DIR", output_dir),
                patch.object(FileOutput, "__iter__", return_value=iter([b"video ", b"data"])),
            ):
                service = ReplicateService()
                video_path = service.generate_video_from_prompt("A dog playing soccer")

            self.assertEqual(video_path.parent, output_dir)
            self.assertEqual(video_path.suffix, ".mp4")
            self.assertEqual(video_path.read_bytes(), b"video data")
            client.run.assert_called_once_with(
                "minimax/video-01",
                input={"prompt": "A dog playing soccer"},
            )

    def test_rejects_empty_video_output(self):
        client = Mock()
        client.models.get.return_value = "minimax/video-01"
        client.run.return_value = []

        with (
            tempfile.TemporaryDirectory() as temp_dir,
            patch("app.services.replicate_service.replicate.Client", return_value=client),
            patch("app.services.replicate_service.VIDEO_OUTPUT_DIR", Path(temp_dir)),
        ):
            service = ReplicateService()
            with self.assertRaisesRegex(ValueError, "no video"):
                service.generate_video_from_prompt("A dog playing soccer")
