from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from database.main_db import add_registration, get_registrations

router = Router()


class Registration(StatesGroup):
    name = State()
    age = State()
    phone = State()


@router.message(Command("form"))
async def start_form(message: Message, state: FSMContext):
    await state.set_state(Registration.name)
    await message.answer("Привет! Давай заполним анкету.\nКак тебя зовут?")


@router.message(Registration.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Registration.age)
    await message.answer("Сколько тебе лет?")


@router.message(Registration.age)
async def get_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Возраст должен быть числом. Попробуй ещё раз.")
        return

    await state.update_data(age=int(message.text))
    await state.set_state(Registration.phone)
    await message.answer("Напиши свой номер телефона:")


@router.message(Registration.phone)
async def get_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)

    data = await state.get_data()

    await add_registration(
        data["name"],
        data["age"],
        data["phone"]
    )

    await message.answer(
        "Анкета успешно заполнена и сохранена в базе данных!\n\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Телефон: {data['phone']}"
    )

    await state.clear()
@router.message(Command("registrations"))
async def show_registrations(message: Message):
    registrations = await get_registrations()

    if not registrations:
        await message.answer("Пока нет сохранённых анкет.")
        return

    text = "Список анкет:\n\n"

    for registration_id, name, age, phone in registrations:
        text += (
            f"ID: {registration_id}\n"
            f"Имя: {name}\n"
            f"Возраст: {age}\n"
            f"Телефон: {phone}\n\n"
        )

    await message.answer(text)