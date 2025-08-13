from aiogram import Router, types
from keyboards import coin_club as coin_club_kb

router = Router()

@router.message(lambda message: message.text == "منو کدیاد کلاب")
async def coin_club_menu(message: types.Message):
    await message.answer(
        "منو کدیاد کلاب:",
        reply_markup=coin_club_kb.coin_club_menu()
    )

# Add other coin club handlers here...
@router.message(lambda message: message.text == "تعداد جم ها")
async def coin_count(message: types.Message):
    await message.answer("تعداد جم‌های شما: 150")