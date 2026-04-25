import sqlite3
import time
from dataclasses import dataclass

@dataclass
class Block:
    blockId: str
    view: int

class BlockProcessor:
    def __init__(self):
        self.votes = set()
        self.blocks = {}
        self.current_view = 0
        self.chain = []

    def process_updates(self):
        conn = sqlite3.connect("voting_system.db")
        cur = conn.cursor()

        # Вибираємо тільки нові (необроблені) події
        cur.execute("SELECT event_id, type, ref_id FROM event_stream WHERE is_processed = 0")
        new_events = cur.fetchall()

        if not new_events:
            conn.close()
            return

        for e_id, e_type, ref_id in new_events:
            if e_type == 'block':
                # Читаємо деталі блоку з таблиці blocks
                cur.execute("SELECT id, appearance FROM blocks WHERE id = ?", (ref_id,))
                res = cur.fetchone()
                if res:
                    # Додаємо у внутрішній словник процесора (як у лабі 2)
                    self.blocks[ref_id] = Block(res[0], res[1])
            
            elif e_type == 'vote':
                # Додаємо голос у множину
                self.votes.add(ref_id)

            cur.execute("UPDATE event_stream SET is_processed = 1 WHERE event_id = ?", (e_id,))

        conn.commit()
        conn.close()
        
        # Після завантаження всіх нових подій — пробуємо оновити ланцюжок
        self.rebuild_chain()

    def rebuild_chain(self):
        changed = True
        while changed:
            changed = False
            for b_id in list(self.blocks.keys()):
                b = self.blocks[b_id]
                # Логіка ланцюжка: номер view збігається + є голос за цей блок
                if b.view == self.current_view and b.blockId in self.votes:
                    self.chain.append(b)
                    print(f"  НОВИЙ БЛОК У ЛАНЦЮЖКУ: {b.blockId} (View: {b.view})")
                    self.current_view += 1
                    del self.blocks[b_id]
                    changed = True
                    break

if __name__ == "__main__":
    processor = BlockProcessor()
    print("=== BLOCK PROCESSOR ЗАПУЩЕНО ===")
    print("Моніторинг бази даних кожні 2 секунди...")
    
    try:
        while True:
            processor.process_updates()
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nПроцесор зупинено.") 