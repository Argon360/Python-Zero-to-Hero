# Exercise 1: SQLite Inventory System
import sqlite3

def init_db():
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    # TODO: Create a table 'products' with id, name, price, and quantity
    conn.commit()
    conn.close()

def add_product(name, price, qty):
    # TODO: Insert a new product
    pass

def get_all_products():
    # TODO: Select and return all products
    pass

if __name__ == "__main__":
    init_db()
    add_product("Laptop", 999.99, 5)
    print(get_all_products())
