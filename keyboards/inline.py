from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton

def admin_panel():
    keyboard = InlineKeyboardMarkup()
    button1 = InlineKeyboardButton("", callback_data="")
    button2 = InlineKeyboardButton("", callback_data="")
    keyboard.add(button1, button2)
    return keyboard