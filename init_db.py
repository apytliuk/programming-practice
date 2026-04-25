import sqlite3

def setup_db():
    conn = sqlite3.connect("voting_system.db")
    cur = conn.cursor()
    
    # Головна таблиця подій (event_stream)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS event_stream (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT, -- 'block' або 'vote'
        ref_id TEXT, -- ID блоку або назва голосу
        is_processed INTEGER DEFAULT 0
    )
    """)
    
    # Таблиці для сутностей
    cur.execute("CREATE TABLE IF NOT EXISTS blocks (id TEXT PRIMARY KEY, appearance INTEGER)")
    cur.execute("CREATE TABLE IF NOT EXISTS voting (block_id TEXT)")
    
    conn.commit()
    conn.close()
    print("База даних успішно ініціалізована.")

if __name__ == "__main__":
    setup_db()