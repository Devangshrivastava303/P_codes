import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR=Path(__file__).resolve().parent
load_dotenv(BASE_DIR /".env")

DATABASE_URL= os.environ["DATABASE_URL"]
SCHEMA_PATH= BASE_DIR/ "schema.sql"

USER_AGENT = os.environ.get("USER_AGENT", "mini-scraper-learning/0.1")
REQUEST_TIMEOUT = float(os.environ.get("REQUEST_TIMEOUT", "20"))
REQUEST_DELAY = float(os.environ.get("REQUEST_DELAY", "1.0"))
MAX_RETRIES = int(os.environ.get("MAX_RETRIES", "3"))
BACKOFF_BASE = float(os.environ.get("BACKOFF_BASE", "2"))