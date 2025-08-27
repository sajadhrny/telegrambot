from aiogram import Router, types

from handlers.teacher import teacher_menu_handler
from keyboards import student as student_kb
from utils.navigation import navigation_stack

router = Router()


async  def student_menu_handler(message: types.Message):
    navigation_stack.push(message.from_user.id,'student')
    await message.answer(
        text='منوی دانشجو ها ',
        reply_markup=student_kb.student_menu()

    )


@router.message(lambda message: message.text == "👨‍🎓 منوی دانشجو")
async def student_menu(message: types.Message):
    await teacher_menu_handler(message)


# Add other student handlers here...
@router.message(lambda message: message.text == "📘 مشاهده دوره‌های ثبت‌نام شده")
async def enrolled_courses(message: types.Message):
    await message.answer("دوره‌های ثبت‌نام شده شما...")