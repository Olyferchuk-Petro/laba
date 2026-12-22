from aiogram import Router
from aiogram.filters import Command
from storage import feed

router = Router()


@router.message(Command("grow"))
async def grow(message):
    await message.answer(feed(message))
