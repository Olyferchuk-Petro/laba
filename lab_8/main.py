import asyncio
from aiogram import Bot, Dispatcher
from config import get_token
from routers import common, grow, pig, top, fallback


async def main():
    bot = Bot(token=get_token())
    dp = Dispatcher()
    dp.include_routers(common.router, grow.router, pig.router, top.router, fallback.router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
