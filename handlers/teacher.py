from aiogram import Router, types
from keyboards import teacher as teacher_kb
from utils.navigation import navigation_stack

router = Router()


async def teacher_menu_handler(message: types.Message):
    # افزودن منوی مدرس به استک ناوبری
    navigation_stack.push(message.from_user.id, "teacher")

    await message.answer(
        "منوی مدرسین:",
        reply_markup=teacher_kb.teacher_menu()
    )


@router.message(lambda message: message.text == "🧑‍🏫 منوی مدرس")
async def teacher_menu(message: types.Message):
    await teacher_menu_handler(message)


# سایر هندلرها باید مسیر قبلی را حفظ کنند
@router.message(lambda message: message.text == "📊 گزارش فروش دوره")
async def sales_report(message: types.Message):
    # برای عملیات زیرمنو، منوی فعلی را در استک نگه می‌داریم
    await message.answer(
        "گزارش فروش دوره‌ها نمایش داده می‌شود...",
        reply_markup=teacher_kb.back_menu()  # کیبورد بازگشت
    )