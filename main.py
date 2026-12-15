
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
import asyncio
import logging
from decouple import config
from datetime import datetime
import random

from handlers.fsm import router as fsm_router
from handlers.products import router as products_router
from database.main_db import create_table

token_bot = config("TOKEN")
bot = Bot(token=token_bot)

router = Router()


@router.message(Command('start'))
async def start_handlar(message: Message):
    await message.answer('Привет, что хотел?')


@router.message(Command('time'))
async def time_handler(message: Message):
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {now}")


@router.message(Command('random'))
async def random_handler(message: Message):
    number = random.randint(1, 100)
    await message.answer(f"Твоё случайное число: {number}")


@router.message(F.text == 'Привет')
async def hello_handler(message: Message):
    await message.answer(
        f'Привет, Твой Телеграмм ID - {message.from_user.id}'
    )


@router.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.jpeg')
    await message.answer_photo(photo=photo)
    await bot.send_message(
        chat_id=message.from_user.id,
        text='Кто-то нажал на /mem'
    )


async def on_startup():
    await create_table()
    print("Бот запущен!")


async def main():
    dp = Dispatcher()
    dp.include_router(router=router)
    dp.include_router(router=fsm_router)
    dp.include_router(router=products_router)

    dp.startup.register(on_startup)

    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
