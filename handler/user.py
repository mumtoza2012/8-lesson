from aiogram import types, Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from keyboard.default_keyboard import main_keyboard, back_keyboard
from states.user import PhoneState

router = Router()


@router.message(F.text == "User")
async def send_message(message: types.Message,  state: FSMContext):
    await message.answer("Ismingizni kiriting",
                         reply_markup=back_keyboard())
    await state.set_state(PhoneState.name)


@router.message(StateFilter("*"), F.text == "🔙 back")
async def get_name(message: types.Message,  state: FSMContext):
    await message.answer(text="Backni bosdingiz",
                         reply_markup=main_keyboard())
    await state.clear()


@router.message(StateFilter(PhoneState.name))
async def get_name(message: types.Message,  state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer(text="Yilini kiriting")
    await state.set_state(PhoneState.year)


@router.message(StateFilter(PhoneState.year))
async def get_age(message: types.Message,  state: FSMContext):
    await state.update_data(year=message.text)
    await message.answer(text="Narxini kiriting")
    await state.set_state(PhoneState.price)


@router.message(StateFilter(PhoneState.price))
async def get_address(message: types.Message,  state: FSMContext):
    data = await state.get_data()
    name = data.get("name")
    year = data.get("year")
    price = message.text

    await state.clear()

    await message.answer(text=f"""{name}ning yili {year} da
Narxi {price}""",
                         reply_markup=main_keyboard())