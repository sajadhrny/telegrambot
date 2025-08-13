from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📚 دوره‌های من")],
            [KeyboardButton(text="📣 اطلاعیه‌ها")],
            [KeyboardButton(text="🎟 ارسال تیکت")],
            [KeyboardButton(text="🧑‍🏫 ارتباط با مدرس / پشتیبانی")],
            [KeyboardButton(text="📈 گزارش‌ها و وضعیت پیشرفت")],
            [KeyboardButton(text="⚙️ تنظیمات")],
            [KeyboardButton(text="🧑‍🏫منو دکمه‌های مخصوص مدرس"),
             KeyboardButton(text="👨‍🎓منو دکمه‌های مخصوص دانشجو")],
            [KeyboardButton(text="منو کدیاد کلاب")]
        ],
        resize_keyboard=True,
        input_field_placeholder="یک گزینه را انتخاب کنید"
    )