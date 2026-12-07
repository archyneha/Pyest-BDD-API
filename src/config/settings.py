"""Central configuration. Values come from environment variables / .env file."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[2]  # project root: src/config/settings.py -> root
load_dotenv(ROOT_DIR / ".env")

BASE_URL = os.getenv("BASE_URL", "https://api.eventhub.rahulshettyacademy.com/api").rstrip("/")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))
DEFAULT_PASSWORD = os.getenv("DEFAULT_PASSWORD", "secret123")
LOG_DIR = ROOT_DIR / "logs"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
