import tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock, patch

from replicate.helpers import FileOutput
from replicate.exceptions import ReplicateError

from app.services.replicate_service import ReplicateService


class ReplicateServiceTests(TestCase):
    def test_returns_replicate_video_bytes_and_name(self):
        client = Mock()
        client.models.get.return_value = "minimax/video-01"
        video_output = FileOutput("https://example.test/video.mp4", client)
        client.run.return_value = [video_output]

        with (
            patch("app.services.replicate_service.replicate.Client", return_value=client),
            patch.object(FileOutput, "read", return_value=b"video data"),
        ):
            service = ReplicateService()
            video_bytes, video_name = service.generate_video_from_prompt("A dog playing soccer")

        self.assertEqual(video_bytes, b"video data")
        self.assertTrue(video_name.endswith(".mp4"))
        client.run.assert_called_once_with(
            "minimax/video-01",
            input={"prompt": "A dog playing soccer"},
        )

    def test_returns_local_mimic_video_when_replicate_has_no_output(self):
        client = Mock()
        client.models.get.return_value = "minimax/video-01"
        client.run.return_value = []

        with tempfile.TemporaryDirectory() as temp_dir:
            mimic_path = Path(temp_dir) / "mimic.mp4"
            mimic_path.write_bytes(b"mock video")
            with (
                patch("app.services.replicate_service.replicate.Client", return_value=client),
                patch("app.services.replicate_service.VIDEO_OUTPUT_DIR", Path(temp_dir)),
            ):
                service = ReplicateService()
                video_bytes, video_name = service.generate_video_from_prompt("A dog playing soccer")

        self.assertEqual(video_bytes, b"mock video")
        self.assertTrue(video_name.endswith(".mp4"))

    def test_returns_local_mimic_video_when_replicate_has_no_credits(self):
        client = Mock()
        client.models.get.return_value = "minimax/video-01"
        client.run.side_effect = ReplicateError(status=402)

        with tempfile.TemporaryDirectory() as temp_dir:
            mimic_path = Path(temp_dir) / "mimic.mp4"
            mimic_path.write_bytes(b"mock video")
            with (
                patch("app.services.replicate_service.replicate.Client", return_value=client),
                patch("app.services.replicate_service.VIDEO_OUTPUT_DIR", Path(temp_dir)),
            ):
                service = ReplicateService()
                video_bytes, video_name = service.generate_video_from_prompt("A dog playing soccer")

        self.assertEqual(video_bytes, b"mock video")
        self.assertTrue(video_name.endswith(".mp4"))
