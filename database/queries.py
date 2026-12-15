table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER
    )
"""

table_product_details = """
    CREATE TABLE IF NOT EXISTS product_details (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        description TEXT,
        photo TEXT,
        FOREIGN KEY (product_id) REFERENCES products(id)
    )
"""



insert_product = """
    INSERT INTO products (name, price)
    VALUES (?, ?)
"""

insert_product_details = """
    INSERT INTO product_details (product_id, description, photo)
    VALUES (?, ?, ?)
"""


table_registrations = """
    CREATE TABLE IF NOT EXISTS registrations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER
    )
"""

table_contacts = """
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        registration_id INTEGER,
        phone TEXT,
        FOREIGN KEY (registration_id) REFERENCES registrations(id)
    )
"""

insert_registration = """
    INSERT INTO registrations (name, age)
    VALUES (?, ?)
"""

insert_contact = """
    INSERT INTO contacts (registration_id, phone)
    VALUES (?, ?)
"""
select_registrations = """
    SELECT registrations.id, registrations.name, registrations.age, contacts.phone
    FROM registrations
    INNER JOIN contacts
        ON registrations.id = contacts.registration_id
"""

delete_product_details = """
    DELETE FROM product_details
    WHERE product_id = ?
"""

delete_product = """
    DELETE FROM products
    WHERE id = ?
"""


select_products = """
    SELECT products.id, products.name, products.price,
           product_details.description, product_details.photo
    FROM products
    INNER JOIN product_details
        ON products.id = product_details.product_id
"""
