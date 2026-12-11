import aiosqlite
from . import queries

path_db = "database/bot.db"


async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_products)
        await conn.execute(queries.table_registrations)
        await conn.execute(queries.table_contacts)
        await conn.commit()

    print("База данных подключена!")


async def add_product_db(name, price, description, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(
            queries.insert_product,
            (name, price, description, photo)
        )
        await conn.commit()



async def add_registration(name, age, phone):
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(
            queries.insert_registration,
            (name, age)
        )

        registration_id = cursor.lastrowid

        await conn.execute(
            queries.insert_contact,
            (registration_id, phone)
        )

        await conn.commit()
        
async def get_registrations():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.select_registrations)
        return await cursor.fetchall()