from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

from database.main_db import get_products_db, delete_product_db
from handlers.buttons import delete_confirm_keyboard

router = Router()


class DeleteProduct(StatesGroup):
    confirmation = State()


@router.message(Command("products"))
async def show_products(message: Message):
    products = await get_products_db()

    if not products:
        await message.answer("Пока товаров нет.")
        return

    for product in products:
        product_id, name, price, description, photo = product

        text = (
            f"Артикул: {product_id}\n"
            f"Название: {name}\n"
            f"Цена: {price} сом\n"
            f"Описание: {description}"
        )

        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="🗑 Удалить",
                        callback_data=f"delete:{product_id}"
                    )
                ]
            ]
        )

        if photo:
            await message.answer_photo(
                photo=photo,
                caption=text,
                reply_markup=keyboard
            )
        else:
            await message.answer(
                text,
                reply_markup=keyboard
            )


@router.callback_query(F.data.startswith("delete:"))
async def ask_delete_confirmation(call: CallbackQuery, state: FSMContext):
    product_id = int(call.data.split(":")[1])

    await state.update_data(product_id=product_id)
    await state.set_state(DeleteProduct.confirmation)

    await call.message.answer(
        f"Ты действительно хочешь удалить товар №{product_id}?",
        reply_markup=delete_confirm_keyboard()
    )

    await call.answer()


@router.callback_query(
    DeleteProduct.confirmation,
    F.data == "confirm_delete"
)
async def confirm_delete(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    product_id = data["product_id"]

    await delete_product_db(product_id)

    await call.message.edit_text(
        f"Товар №{product_id} успешно удалён!"
    )

    await state.clear()
    await call.answer()


@router.callback_query(
    DeleteProduct.confirmation,
    F.data == "cancel_delete"
)
async def cancel_delete(call: CallbackQuery, state: FSMContext):
    await call.message.edit_text("Удаление товара отменено.")

    await state.clear()
    await call.answer()
