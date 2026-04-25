import sqlite3
from dataclasses import dataclass
from typing import List, Optional

# --- Вправа 1: Створення класів для 4 сутностей ---

@dataclass
class Block:
    id: str
    appearance: int
    desc: Optional[str] = None
    img: Optional[bytes] = None

    @staticmethod
    def get_all(cursor) -> List['Block']:
        """Метод для отримання всіх блоків з БД (Вправа 2)"""
        cursor.execute("SELECT id, appearance, desc, img FROM blocks")
        rows = cursor.fetchall() #Повертає список усіх знайдених рядків.
        #Якщо нічого не знайдено, поверне порожній список [].
        return [Block(*row) for row in rows]

@dataclass
class Source:
    id: int
    ip_addr: str
    country_code: str

    @staticmethod
    def get_by_id(cursor, source_id: int) -> Optional['Source']:
        """Метод для пошуку джерела за ID ("""
        cursor.execute("SELECT id, ip_addr, country_code FROM sources WHERE id = ?", (source_id,)) #
        row = cursor.fetchone() #Повертає лише один наступний рядок з результатів запиту (як кортеж). 
        #Якщо даних більше немає, поверне None. Зручно для пошуку по ID.
        return Source(*row) if row else None

@dataclass
class Person:
    id: int
    name: str
    addr: str

    @staticmethod #Ця функція живе всередині класу, але їй не потрібно знати нічого про конкретний об'єкт (self) цього класу 
    def get_all(cursor) -> List['Person']:
        """Метод для отримання всіх користувачів (Вправа 2)"""
        cursor.execute("SELECT id, name, addr FROM persons")
        rows = cursor.fetchall()  # FETCH VS FETCHALL
        return [Person(*row) for row in rows]

@dataclass
class Voting:
    block_id: str
    voter_id: int
    timestamp: str
    source_id: int

    @staticmethod
    def get_by_block(cursor, block_id: str) -> List['Voting']:
        """Метод для отримання всіх голосів за конкретний блок """
        cursor.execute("SELECT * FROM voting WHERE block_id = ?", (block_id,)) #Він вказує бібліотеці sqlite3, що в це місце пізніше будуть підставлені реальні дані.
        rows = cursor.fetchall()
        return [Voting(*row) for row in rows] #ПОВТОРИТИ *Розпаковує список у позиційні аргументи функції. **Розпаковує словник у іменовані аргументи.


# --- Вправа 2: Демонстрація роботи SELECT всередині методів ---

def main():
    # Підключаємося до бази з 3-ї лаби
    conn = sqlite3.connect("voting_system.db")
    cur = conn.cursor()

    print("--- Список всіх блоків (через метод класу Block) ---")
    all_blocks = Block.get_all(cur)
    for b in all_blocks:
        print(f"ID: {b.id}, Вигляд: {b.appearance}, Опис: {b.desc}")

    print("\n--- Пошук джерела за ID (через метод класу Source) ---")
    source = Source.get_by_id(cur, 1)
    if source:
        print(f"Джерело знайдено: IP {source.ip_addr}, Країна: {source.country_code}")

    print("\n--- Список всіх осіб (через метод класу Person) ---")
    people = Person.get_all(cur)
    for p in people:
        print(f"Ім'я: {p.name}, Місто: {p.addr}")

    print("\n--- Голоси за блок '0xABC123' (через метод класу Voting) ---")
    votes = Voting.get_by_block(cur, '0xABC123')
    for v in votes:
        print(f"Час: {v.timestamp}, ID : {v.voter_id}")

    conn.close()

if __name__ == "__main__":
    main()