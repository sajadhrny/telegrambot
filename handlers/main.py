from aiogram import Router, types,F
from aiogram.filters import Command
from keyboards import main as main_kb
from utils.navigation import navigation_stack


router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):

    navigation_stack.clear(message.from_user.id)


    navigation_stack.push(message.from_user.id, "main")
    await message.answer(
        "سلام! به ربات کدیاد خوش آمدید. لطفا یک گزینه را انتخاب کنید:",
        reply_markup=main_kb.main_menu()
    )


@router.message(F.text == "🔙 بازگشت به مرحله قبل")
async def back_to_previous(message: types.Message):
    user_id = message.from_user.id
    previous_menu = navigation_stack.pop(user_id)

    if not previous_menu:
        await message.answer(
            "شما در منوی اصلی هستید",
            reply_markup=main_kb.main_menu()
        )
        return

    # بر اساس منوی قبلی، صفحه مربوطه را نمایش می‌دهیم
    if previous_menu == "teacher":
        from handlers.teacher import teacher_menu_handler
        await teacher_menu_handler(message)
    elif previous_menu == "student":
        from handlers.student import student_menu_handler
        await student_menu_handler(message)
    elif previous_menu == "settings":
        from handlers.settings import settings_menu_handler
        await settings_menu_handler(message)
    elif previous_menu == "coin_club":
        from handlers.coin_club import coin_club_menu_handler
        await coin_club_menu_handler(message)
    else:
        await message.answer(
            "منوی اصلی:",
            reply_markup=main_kb.main_menu()
        )


@router.message(F.text == "🏠 بازگشت به منوی اصلی")
async def back_to_main(message: types.Message):
    # پاک کردن مسیرهای کاربر و برگشت به منوی اصلی
    navigation_stack.clear(message.from_user.id)
    navigation_stack.push(message.from_user.id, "main")

    await message.answer(
        "منوی اصلی:",
        reply_markup=main_kb.main_menu()
    )