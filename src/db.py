import sqlite3

DB_PATH = "src/database.db"

def dict_from_row(row):
    return {"id": row[0], "name": row[1], "price": row[2], "category": row[3]}


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    try:
        with get_connection() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS goods (
                id INTEGER PRIMARY KEY, 
                name text NOT NULL, 
                price NUMERIC NOT NULL, 
                category text NOT NULL)""")
        return "Database created successfully"
    except sqlite3.OperationalError as e:
        return f"Failed to open database: {e}"


def add_data(name, price, category):
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO goods(name, price, category) VALUES (?, ?, ?)",
                (name, price, category)
            )
        return f"{name} : {price} : {category} successfully added"
    except sqlite3.OperationalError as e:
        return f"Failed to add data: {e}"


def get_all_data():
    try:
        with get_connection() as conn:
            rows = conn.execute("SELECT * FROM goods").fetchall()
            return [dict(row) for row in rows]
    except sqlite3.OperationalError as e:
        return f"Failed to get all data: {e}"


def get_element_by_id(id):
    try:
        with get_connection() as conn:
            row = conn.execute("SELECT * FROM goods WHERE id = ?", (id,)).fetchone()
            return dict(row) if row else None
    except sqlite3.OperationalError as e:
        return f"Failed to get data by id: {e}"


def remove_element_by_id(id):
    try:
        with get_connection() as conn:
            conn.execute("DELETE FROM goods WHERE id = ?", (id,))
        return f"Element with id={id} successfully removed"
    except sqlite3.OperationalError as e:
        return f"Failed to remove data by id: {e}"
