from aiogram import Router, types
from keyboards import settings as settings_kb
from utils.navigation import navigation_stack

router = Router()


async def settings_menu_handler(message: types.Message):
    navigation_stack.push(message.from_user.id,'settings')

    await message.answer(
        ' تنظیمات',
        reply_markup=settings_kb.settings_menu()

    )





@router.message(lambda message: message.text == "⚙️ تنظیمات")
async def settings_menu(message: types.Message):
    await settings_menu_handler(message)


# Add other settings handlers here...
@router.message(lambda message: message.text == "🔚 خروج از حساب")
async def logout(message: types.Message):
    await message.answer("شما با موفقیت از حساب کاربری خارج شدید.",
                         reply_markup=settings_kb.back_menu())