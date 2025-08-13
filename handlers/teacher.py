from aiogram import Router, types
from keyboards import teacher as teacher_kb

router = Router()

@router.message(lambda message: message.text == "🧑‍🏫منو دکمه‌های مخصوص مدرس")
async def teacher_menu(message: types.Message):
    await message.answer(
        "منوی مدرسین:",
        reply_markup=teacher_kb.teacher_menu()
    )

# Add other teacher handlers here...
@router.message(lambda message: message.text == "📊 گزارش فروش دوره")
async def sales_report(message: types.Message):
    await message.answer("گزارش فروش دوره‌ها نمایش داده می‌شود...")