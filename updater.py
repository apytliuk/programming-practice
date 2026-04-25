import sqlite3

def add_event(event_type, ref_id):
    conn = sqlite3.connect("voting_system.db")
    cur = conn.cursor()
    
    # 1. Записуємо дані у відповідну таблицю
    if event_type == 'block':
        cur.execute("INSERT OR IGNORE INTO blocks (id, appearance) VALUES (?, 0)", (ref_id,))
    elif event_type == 'vote':
        cur.execute("INSERT INTO voting (block_id) VALUES (?)", (ref_id,))
    
    # 2. Оновлюємо потік подій (event_stream)
    cur.execute("INSERT INTO event_stream (type, ref_id) VALUES (?, ?)", (event_type, ref_id))
    
    conn.commit()
    conn.close()
    print(f"Подію '{event_type}' з ID '{ref_id}' записано в БД.")

if __name__ == "__main__":
    print("=== UPDATER CONSOLE ===")
    print("Формат: <тип> <ідентифікатор> (наприклад: block 0x1 або vote 0x1)")
    print("Введіть 'exit' для завершення.")
    
    while True:
        user_input = input("\nВведіть подію: ").strip().split()
        
        if not user_input: continue
        if user_input[0].lower() == 'exit': break
        
        if len(user_input) == 2:
            etype, eid = user_input[0].lower(), user_input[1]
            if etype in ['block', 'vote']:
                add_event(etype, eid)
            else:
                print("Помилка: тип має бути 'block' або 'vote'")
        else:
            print("Помилка: використовуйте формат '<тип> <ідентифікатор>'")