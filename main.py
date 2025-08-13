import asyncio
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

# Import routers
from handlers import main as main_router
from handlers import teacher, student, settings, coin_club

BOT_TOKEN = "YOUR_BOT_TOKEN"

async def main():
    bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Include routers
    dp.include_router(main_router.router)
    dp.include_router(teacher.router)
    dp.include_router(student.router)
    dp.include_router(settings.router)
    dp.include_router(coin_club.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())