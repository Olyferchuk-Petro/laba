"""Роутер групової гри з кабанчиками (/grow, /pig, /top)."""

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

import storage

router = Router(name="pig")
router.message.filter(F.chat.type.in_({"group", "supergroup"}))


@router.message(Command("grow"))
async def cmd_grow(message: Message) -> None:
    if not message.from_user:
        return
    await message.answer(
        storage.feed_pig(message.chat.id, message.from_user.id, message.from_user.full_name)
    )


@router.message(Command("pig"))
async def cmd_pig(message: Message) -> None:
    if not message.from_user:
        return
    pig = storage.get_pig(message.chat.id, message.from_user.id, message.from_user.full_name)
    await message.answer(f"🐗 {pig['name']}\n⚖️ Вага: {pig['weight']} кг")


@router.message(Command("top"))
async def cmd_top(message: Message) -> None:
    pigs = storage.get_top(message.chat.id)
    if not pigs:
        await message.answer("🐷 У групі ще немає кабанчиків. Напиши /grow!")
        return

    lines = ["🏆 Топ кабанчиків групи:"]
    for i, pig in enumerate(pigs, start=1):
        lines.append(f"{i}. {pig['name']} ({pig['owner']}) — {pig['weight']} кг")
    await message.answer("\n".join(lines))
