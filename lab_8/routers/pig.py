from aiogram import Router
from aiogram.filters import Command, CommandObject
from storage import get_pig, save

router = Router()


@router.message(Command("pig"))
async def pig(message):
    data = get_pig(message)
    await message.answer(f"🐗 {data['name']} — {data['weight']} кг")


@router.message(Command("name"))
async def rename(message, command: CommandObject):
    name = (command.args or "").strip()
    if not name or len(name) > 20 or "\n" in name:
        await message.answer("До 20 символів. Приклад: /name Боря")
        return
    get_pig(message)["name"] = name
    save()
    await message.answer(f"🐗 Тепер я {name}!")
