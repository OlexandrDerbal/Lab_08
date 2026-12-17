import sqlite3
from contextlib import closing
from pathlib import Path

from .database import configure


def find_products(path: Path, name: str = "", category: str = "") -> list[sqlite3.Row]:
    sql = """
        SELECT p.id, p.name, c.name AS category, p.price, p.quantity
        FROM products AS p JOIN categories AS c ON c.id = p.category_id
        WHERE instr(fold(p.name), ?) > 0
          AND (? = '' OR fold(c.name) = ?)
        ORDER BY p.id
    """
    key = category.strip().casefold()
    params = (name.strip().casefold(), key, key)
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
        configure(conn, None)
        conn.row_factory = sqlite3.Row
        return conn.execute(sql, params).fetchall()
