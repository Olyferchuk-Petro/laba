from aiogram import Router
from aiogram.filters import Command

router = Router()


@router.message(Command("start", "help"))
async def help_command(message):
    await message.answer(
        "🐗 Чатовий хряк\n/grow — годувати раз на 22 год\n"
        "/pig — вага\n/name Боря — змінити ім’я\n/top — рейтинг"
    )
