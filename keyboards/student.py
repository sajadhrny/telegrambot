from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def student_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📘 مشاهده دوره‌های ثبت‌نام شده")],
            [KeyboardButton(text="✅ بررسی وضعیت پیشرفت")],
            [KeyboardButton(text="🎫 ثبت تیکت جدید")],
            [KeyboardButton(text="🔔 اطلاعیه‌های مدرس")],
            [KeyboardButton(text="💬 ارتباط با پشتیبانی / مدرس")],
            [KeyboardButton(text="📢 دریافت آپدیت دوره")],
            [KeyboardButton(text="🔙 بازگشت به مرحله قبل"), KeyboardButton(text="🏠 بازگشت به منوی اصلی")]
        ],
        resize_keyboard=True
    )

