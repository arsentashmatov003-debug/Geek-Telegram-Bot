table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        description TEXT,
        photo TEXT
    )
"""

insert_product = """
    INSERT INTO products (name, price, description, photo)
    VALUES (?, ?, ?, ?)
"""

table_registrations = """
    CREATE TABLE IF NOT EXISTS registrations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        phone TEXT
    )
"""

insert_registration = """
    INSERT INTO registrations (name, age, phone)
    VALUES (?, ?, ?)
"""