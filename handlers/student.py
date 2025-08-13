from aiogram import Router, types
from keyboards import student as student_kb

router = Router()

@router.message(lambda message: message.text == "👨‍🎓منو دکمه‌های مخصوص دانشجو")
async def student_menu(message: types.Message):
    await message.answer(
        "منوی دانشجویان:",
        reply_markup=student_kb.student_menu()
    )

# Add other student handlers here...
@router.message(lambda message: message.text == "📘 مشاهده دوره‌های ثبت‌نام شده")
async def enrolled_courses(message: types.Message):
    await message.answer("دوره‌های ثبت‌نام شده شما...")