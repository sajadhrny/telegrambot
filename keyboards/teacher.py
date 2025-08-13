from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def teacher_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📊 گزارش فروش دوره")],
            [KeyboardButton(text="👨‍🎓 وضعیت دانشجویان")],
            # ... سایر دکمه‌ها
            [KeyboardButton(text="🔙 بازگشت به مرحله قبل"), KeyboardButton(text="🏠 بازگشت به منوی اصلی")]
        ],
        resize_keyboard=True
    )

def back_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🔙 بازگشت به مرحله قبل"), KeyboardButton(text="🏠 بازگشت به منوی اصلی")]
        ],
        resize_keyboard=True
    )