from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_admin_panel():
    keyboard = [
        [InlineKeyboardButton("حالة البوت", callback_data="status")],
        [InlineKeyboardButton("إعدادات الحماية", callback_data="security")],
        [InlineKeyboardButton("البلاغات", callback_data="reports")],
        [InlineKeyboardButton("الإحصائيات", callback_data="stats")],
        [InlineKeyboardButton("وضع الطوارئ", callback_data="emergency")]
    ]

    return InlineKeyboardMarkup(keyboard)
