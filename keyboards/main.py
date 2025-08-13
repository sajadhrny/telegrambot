from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[

            [KeyboardButton(text="📚 دوره‌های من"), KeyboardButton(text="📣 اطلاعیه‌ها")],
            [KeyboardButton(text="🎟 ارسال تیکت"), KeyboardButton(text="📈 گزارش پیشرفت")],


            [KeyboardButton(text="🧑‍🏫 منوی مدرس"), KeyboardButton(text="👨‍🎓 منوی دانشجو")],
            [KeyboardButton(text="⚙️ تنظیمات"), KeyboardButton(text="🪙 کدیاد کلاب")],


            [KeyboardButton(text="🧑‍🏫 ارتباط با مدرس/پشتیبانی")]
        ],
        resize_keyboard=True,
        input_field_placeholder="لطفاً یک گزینه را انتخاب کنید"
    )