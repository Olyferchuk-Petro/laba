"""Конфігурація бота: безпечне завантаження BOT_TOKEN з .env."""

import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "pigs.json")
COOLDOWN_SECONDS = 24 * 60 * 60  # КД 24 години

load_dotenv(os.path.join(BASE_DIR, ".env"))

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
if not BOT_TOKEN or BOT_TOKEN == "your_telegram_bot_token_here":
    raise RuntimeError("Токен не знайдено! Додай BOT_TOKEN у файл .env")
