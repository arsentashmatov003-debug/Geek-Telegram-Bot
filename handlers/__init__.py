from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from database.main_db import get_products_db

router = Router()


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

        await message.answer_photo(
            photo=photo,
            caption=text
        )
