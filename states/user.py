from aiogram.fsm.state import StatesGroup, State


class PhoneState(StatesGroup):
    name = State()
    year = State()
    price = State()