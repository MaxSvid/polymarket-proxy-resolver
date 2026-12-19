import os
import sqlite3

os.makedirs("database", exist_ok=True)

connection = sqlite3.connect("database/wallets.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS wallets_addresses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        proxy_wallet TEXT UNIQUE NOT NULL,
        owner_eoa TEXT,
        profile_name TEXT,
        is_proxy_contract INTEGER DEFAULT 0,
        usdc_balance REAL DEFAULT 0.0,
        open_positions_count INTEGER DEFAULT 0,
        total_position_value REAL DEFAULT 0.0,
        label TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

connection.commit()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table' AND name = 'wallets_addresses'
""")

print("Table exists:", cursor.fetchone() is not None)

connection.close()