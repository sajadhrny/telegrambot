import asyncio
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties  # اضافه کردن این خط

# Import routers
from handlers import main as main_router
from handlers import teacher, student, settings, coin_club
from utils.navigation import navigation_stack

BOT_TOKEN = "8333806755:AAF3CkeWTXig7PIrc5bcpvvXnDP6cWtX5EA"

async def main():

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Include routers
    dp.include_router(main_router.router)
    dp.include_router(teacher.router)
    dp.include_router(student.router)
    dp.include_router(settings.router)
    dp.include_router(coin_club.router)

    @dp.startup()
    async def on_startup():
        navigation_stack.stacks.clear()


    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())