import sqlite3

DB_NAME = "cell_simulation.db"

def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    # Environments Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS environments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT
    );
    """)

    # Factors Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS factors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        environment_id INTEGER,
        damage_health REAL DEFAULT 0,
        damage_energy REAL DEFAULT 0,
        effect_temperature REAL DEFAULT 0,
        FOREIGN KEY (environment_id) REFERENCES environments(id)
    );
    """)

    # Cells Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cells (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        health REAL DEFAULT 100,
        energy REAL DEFAULT 100,
        temperature REAL DEFAULT 37,
        status TEXT DEFAULT 'alive'
    );
    """)

    conn.commit()
    conn.close()