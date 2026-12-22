from aiogram import F, Router

router = Router()


@router.message((F.chat.type == "private") | F.text.startswith("/"))
async def unknown(message):
    await message.answer("Команди — /help")
