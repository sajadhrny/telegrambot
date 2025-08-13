from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def teacher_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📊 گزارش فروش دوره")],
            [KeyboardButton(text="👨‍🎓 وضعیت دانشجویان")],
            [KeyboardButton(text="✍️ ویرایش محتوای دوره")],
            [KeyboardButton(text="📢 ارسال اطلاعیه به دانشجوها")],
            [KeyboardButton(text="🚀 ایجاد کد تخفیف")],
            [KeyboardButton(text="🗂 مدیریت تیکت‌ها")],
            [KeyboardButton(text="🔄 اطلاع‌رسانی آپدیت دوره")],
            [KeyboardButton(text="📤 ارسال فایل یا تمرین جدید")],
            [KeyboardButton(text="🔙 بازگشت به منوی اصلی")]
        ],
        resize_keyboard=True
    )