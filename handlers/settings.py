from aiogram import Router, types
from keyboards import settings as settings_kb

router = Router()

@router.message(lambda message: message.text == "⚙️ تنظیمات")
async def settings_menu(message: types.Message):
    await message.answer(
        "منوی تنظیمات:",
        reply_markup=settings_kb.settings_menu()
    )

# Add other settings handlers here...
@router.message(lambda message: message.text == "🔚 خروج از حساب")
async def logout(message: types.Message):
    await message.answer("شما با موفقیت از حساب کاربری خارج شدید.")