
import os
from pathlib import Path
from dotenv import load_dotenv

# Find the root project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env
load_dotenv(BASE_DIR / ".env")


class Config:
    APP_NAME = os.getenv("APP_NAME", "KnowFlow-AI")

    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    API_KEY = os.getenv("API_KEY", "")

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


# Create configuration object
config = Config()
