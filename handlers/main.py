from aiogram import Router, types
from aiogram.filters import Command
from keyboards import main as main_kb

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "سلام! به ربات آموزشی خوش آمدید. لطفا یک گزینه را انتخاب کنید:",
        reply_markup=main_kb.main_menu()
    )

@router.message(lambda message: message.text == "🔙 بازگشت به منوی اصلی")
async def back_to_main(message: types.Message):
    await message.answer(
        "منوی اصلی:",
        reply_markup=main_kb.main_menu()
    )