from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def settings_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📞 ارتباط با پشتیبانی")],
            [KeyboardButton(text="ورود به حساب")],
            [KeyboardButton(text="بازیابی رمز عبور از طریق وبسایت")],
            [KeyboardButton(text="🔚 خروج از حساب")],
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