import sqlite3

# 1. Створюємо з'єднання та курсор
con = sqlite3.connect("voting_system.db")
cur = con.cursor()

# 2. Створюємо таблиці (CREATE TABLE)
# Використовуємо відповідні типи даних: INTEGER (ціле число), TEXT (рядок), BLOB (двійкові дані)

cur.execute("""
CREATE TABLE IF NOT EXISTS blocks (
    id TEXT PRIMARY KEY,
    appearance INTEGER,
    desc TEXT,
    img BLOB
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY,
    ip_addr TEXT,
    country_code TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS persons (
    id INTEGER PRIMARY KEY,
    name TEXT,
    addr TEXT
)
""")

# Таблиця з зовнішніми ключами
cur.execute("""
CREATE TABLE IF NOT EXISTS voting (
    block_id TEXT,
    voter_id INTEGER,
    timestamp DATETIME,
    source_id INTEGER,
    FOREIGN KEY (block_id) REFERENCES blocks (id),
    FOREIGN KEY (voter_id) REFERENCES persons (id),
    FOREIGN KEY (source_id) REFERENCES sources (id)
)
""")

# 3. Вставка тестових даних (INSERT INTO)
# Використовуємо параметризовані запити для безпеки

# Дані для блоків
blocks_data = [('0xABC123', 1, 'Перший блок', None), ('0xDEF456', 2, 'Другий блок', None)]
cur.executemany("INSERT OR IGNORE INTO blocks VALUES(?, ?, ?, ?)", blocks_data)

# Дані для джерел
sources_data = [(1, '192.168.1.1', 'UA'), (2, '1.1.1.1', 'US')]
cur.executemany("INSERT OR IGNORE INTO sources VALUES(?, ?, ?)", sources_data)

# Дані для осіб
persons_data = [(101, 'Олександр', 'Київ'), (102, 'Марія', 'Львів')]
cur.executemany("INSERT OR IGNORE INTO persons VALUES(?, ?, ?)", persons_data)

for a in persons_data:
    cur.execute("INSERT OR IGNORE INTO persons VALUES(?, ?, ?)", a)
# Дані для голосування
voting_data = [('0xABC123', 101, '2026-03-17 13:20:00', 1)]
cur.executemany("INSERT INTO voting VALUES(?, ?, ?, ?)", voting_data)

# 4. Зберігаємо зміни та закриваємо
con.commit()
con.close()