from aiogram import Router
from aiogram.filters import Command
from storage import pigs

router = Router()


@router.message(Command("top"))
async def top(message):
    group = pigs.get(str(message.chat.id), {})
    if not group:
        await message.answer("Рейтинг порожній. Напиши /grow")
        return
    leaders = sorted(group.values(), key=lambda pig: pig["weight"], reverse=True)
    lines = ["🏆 Топ хряків"]
    for i, pig in enumerate(leaders[:10], 1):
        lines.append(f"{i}. {pig['name']} ({pig['owner']}) — {pig['weight']} кг")
    await message.answer("\n".join(lines))
