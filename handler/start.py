from aiogram import types, Router
from aiogram.filters import Command
from keyboard.default_keyboard import main_keyboard

router = Router()


@router.message(Command('start'))
async def send_message(message: types.Message):
    await message.answer("Salom botga xush kelibsiz",
                         reply_markup=main_keyboard())


