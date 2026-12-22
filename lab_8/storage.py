import json
from math import ceil
from pathlib import Path
from random import choice
from time import time

FILE = Path(__file__).with_name("pigs.json")
COOLDOWN = 22 * 3600
source = FILE if FILE.exists() else FILE.parent / "data" / "pigs.json"
pigs = json.loads(source.read_text(encoding="utf-8")) if source.exists() else {}

# У старих записах імена зберігалися під іншими ключами.
for group in pigs.values():
    for pig in group.values():
        if "pig_name" in pig:
            pig["name"] = pig.pop("pig_name")
            pig["owner"] = pig.pop("owner_name")


def save():
    FILE.write_text(json.dumps(pigs, ensure_ascii=False), encoding="utf-8")


def get_pig(message):
    group = pigs.setdefault(str(message.chat.id), {})
    user = str(message.from_user.id)
    if user not in group:
        group[user] = {"name": "Хряк", "owner": message.from_user.first_name,
                       "weight": 10, "last_feed": 0}
        save()
    return group[user]


def feed(message):
    pig = get_pig(message)
    now = time()
    left = pig["last_feed"] + COOLDOWN - now
    if left > 0:
        hours, minutes = divmod(ceil(left / 60), 60)
        return f"Ще {hours} год {minutes} хв"

    changes = [-2, -1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    change = choice([kg for kg in changes if pig["weight"] + kg > 0])
    pig["weight"] += change
    pig["last_feed"] = now
    save()
    return f"🐗 {pig['name']}: {change:+} кг. Вага: {pig['weight']} кг"
