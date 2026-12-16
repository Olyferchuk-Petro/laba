"""Головний файл запуску grow-бота на aiogram."""

import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from routers.pig import router as pig_router
from routers.start import router as start_router


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Підключаємо роутери, розбиті за логікою по різних файлах
    dp.include_routers(pig_router, start_router)

    print("Бот на aiogram запущений...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
