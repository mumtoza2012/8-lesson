from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="User")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
        ],
        resize_keyboard=True
    )
    return rkm


def back_keyboard():
    button = KeyboardButton(text="🔙 back")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
        ],
        resize_keyboard=True
    )
    return rkm




