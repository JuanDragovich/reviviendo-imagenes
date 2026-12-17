from pathlib import Path

TEMP_DIR = Path(__file__).resolve().parents[1] / "temp"
TEMP_DIR.mkdir(parents=True, exist_ok=True)