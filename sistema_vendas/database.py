import sqlite3
import os

DB_PATH = "database/db.sqlite"

def conectar():
    return sqlite3.connect(DB_PATH)

def criar_tabelas():
    if not os.path.exists("database"):
        os.makedirs("database")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

