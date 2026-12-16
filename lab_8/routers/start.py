"""Роутер стартових команд (/start, /help) та підказки для ЛС."""

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router(name="start")


@router.message(CommandStart())
@router.message(Command("help"))
async def cmd_start(message: Message) -> None:
    await message.answer(
        "🐗 Привіт! Це grow-бот «Вирости кабанчика».\n\n"
        "Команди в групі:\n"
        "/grow — погодувати кабанчика (раз на 24 год, від -2 до +10 кг)\n"
        "/pig — вага твого кабанчика\n"
        "/top — топ кабанчиків групи"
    )


@router.message(F.chat.type == "private", F.text.startswith("/"))
async def private_hint(message: Message) -> None:
    await message.answer("👥 Додай бота в групу — кабанчики ростуть тільки там!")
