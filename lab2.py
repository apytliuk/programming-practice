from dataclasses import dataclass

@dataclass
class Block:
    blockId: str
    view: int

# Читаємо файл
with open('lab2.csv') as data:
    next(data)  # пропускаємо заголовок
    
    votes = set()      
    blocks = {}  # Замінили [] на {}
    current_view = 0
    chain = []

    for line in data:
        line = line.strip()
        if not line: continue
        
        recordType, blockId, vote, view = [s.strip() for s in line.split(',')]
        print(recordType, blockId, vote, view)
        
        if recordType == 'block':
            new_block = Block(blockId, int(view))
            # Зберігаємо у словник, де ключ — це blockId
            blocks[blockId] = new_block
        elif recordType == 'vote':
            votes.add(vote)

        changed = True
        while changed:
            changed = False
            # Перевіряємо блоки, які є в словнику
            for b_id in list(blocks.keys()):
                b = blocks[b_id]
                if b.view == current_view and b.blockId in votes:
                    chain.append(b)
                    current_view += 1
                    del blocks[b_id] # Видаляємо зі словника
                    changed = True
                    break 

for b in chain:
    print(b)
#прочитати про dictinory 