import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

# Завантажуємо змінні з файлу .env
load_dotenv()

# Приховування токена `
BOT_TOKEN = os.getenv("TOKEN")

if not BOT_TOKEN:
    raise ValueError("Токен не знайдено! Перевір файл .env")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Обробка команди /start
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer("Привіт! Я ехо-бот на aiogram. Напиши мені щось.")


# Ехо-обробник для будь-яких інших повідомлень
@dp.message()
async def echo_handler(message: types.Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.answer("Я вмію повторювати лише текст.")


# Головна асинхронна функція запуску
async def main():
    print("Бот запущений...")
    await dp.start_polling(bot)


# Обов'язкова точка входу
if __name__ == "__main__":
    asyncio.run(main())