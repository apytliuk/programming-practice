## Опис компонентів системи

### 1. Моделі даних (Data Layer)
Використовується **Pydantic** для суворої валідації полів:
* `Block` — структура блоку (ID, черговість, опис).
* `Source` — джерело даних (IP-адреса, код країни).
* `Voting` — запис про голос користувача.

### 2. Взаємодія з БД (Persistence Layer)
Вся інформація зберігається в **SQLite**. 
* Таблиця `event_stream` працює як черга вхідних подій.
* Таблиця `blocks` зберігає вже оброблені та підтверджені блоки.

### 3. Логіка обробки (Business Logic)
* **updater.py**: Імітує дії користувача, додаючи нові події "block" або "vote" до бази.
* **block_processor.py**: Фоновий процес, який моніторить базу, перевіряє умови створення нового блоку та оновлює ланцюжок.

### 4. Тестування (Quality Assurance)
За допомогою **pytest** реалізовано автоматичну перевірку валідації даних, що гарантує цілісність системи.

```mermaid
graph LR
    subgraph "Input Layer"
    U[updater.py]
    end

    subgraph "Data Storage (SQLite)"
    DB1[(event_stream)]
    DB2[(blocks/voting)]
    end

    subgraph "Processing Layer"
    BP[block_processor.py]
    V[Pydantic Validation]
    end

    U -->|SQL INSERT| DB1
    DB1 -->|Fetch Events| BP
    BP -->|Check Rules| V
    V -->|Validated Data| DB2
```