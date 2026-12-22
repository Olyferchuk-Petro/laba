import os
from pathlib import Path
from dotenv import load_dotenv


def get_token():
    load_dotenv(Path(__file__).with_name(".env"))
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Додай BOT_TOKEN у файл .env")
    return token
