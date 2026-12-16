"""Збереження та проста логіка росту кабанчиків у групі (-2..+10 кг, КД 24 год)."""

import json
import os
import random
import time

from config import COOLDOWN_SECONDS, DATA_FILE


def _load_data() -> dict:
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_data(data: dict) -> None:
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _normalize_pig(pig: dict, user_name: str = "Гравець") -> dict:
    owner = pig.pop("owner_name", None) or pig.get("owner") or user_name
    name = pig.pop("pig_name", None) or pig.get("name") or f"Кабанчик {owner}"[:32]
    pig["owner"] = owner
    pig["name"] = name
    pig.setdefault("weight", 10)
    pig.setdefault("last_feed", 0.0)
    return pig


def _get_or_create(data: dict, chat_id: int, user_id: int, user_name: str) -> dict:
    group = data.setdefault(str(chat_id), {})
    uid = str(user_id)
    if uid not in group:
        group[uid] = _normalize_pig({}, user_name)
    else:
        group[uid]["owner"] = user_name
        _normalize_pig(group[uid], user_name)
    return group[uid]


def feed_pig(chat_id: int, user_id: int, user_name: str) -> str:
    """Годує кабанчика (-2..+10 кг) з перевіркою КД 24 години."""
    data = _load_data()
    pig = _get_or_create(data, chat_id, user_id, user_name)

    now = time.time()
    passed = now - pig["last_feed"]
    if passed < COOLDOWN_SECONDS:
        left = int(COOLDOWN_SECONDS - passed)
        hours = left // 3600
        minutes = (left % 3600) // 60 or (1 if left < 3600 else 0)
        return f"⏳ {pig['name']} ще ситий! Спробуй через {hours} год {minutes} хв."

    change = random.randint(-2, 10)
    pig["weight"] = max(1, pig["weight"] + change)
    pig["last_feed"] = now
    _save_data(data)

    if change > 0:
        return f"🌾 {pig['name']} поїв і набрав +{change} кг!\n⚖️ Тепер важить: {pig['weight']} кг"
    if change < 0:
        return f"💨 {pig['name']} побігав і скинув {change} кг!\n⚖️ Тепер важить: {pig['weight']} кг"
    return f"🐷 {pig['name']} не змінив вагу (0 кг).\n⚖️ Тепер важить: {pig['weight']} кг"


def get_pig(chat_id: int, user_id: int, user_name: str) -> dict:
    """Повертає дані кабанчика користувача в групі."""
    data = _load_data()
    pig = _get_or_create(data, chat_id, user_id, user_name)
    _save_data(data)
    return pig


def get_top(chat_id: int) -> list[dict]:
    """Повертає топ-10 кабанчиків групи за вагою."""
    data = _load_data()
    pigs = [_normalize_pig(p) for p in data.get(str(chat_id), {}).values()]
    pigs.sort(key=lambda p: p["weight"], reverse=True)
    return pigs[:10]
