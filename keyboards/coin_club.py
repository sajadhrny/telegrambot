from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def coin_club_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="تعداد جم ها")],
            [KeyboardButton(text="افزایش تعداد جم ها")],
            [KeyboardButton(text="معرفی دوستان")],
            [KeyboardButton(text="عضو در چنل های ما")],
            [KeyboardButton(text="🔙 بازگشت به منوی اصلی")]
        ],
        resize_keyboard=True
    )