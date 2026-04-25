import pytest
from pydantic import ValidationError
from models import Block, Source, Person

# Тести для Block
def test_valid_block():
    b = Block(id="a1b2c3d4", view=100)
    assert b.id == "a1b2c3d4"
    assert b.view == 100

def test_invalid_block_id():
    with pytest.raises(ValidationError):
        # Помилка: ID занадто короткий (має бути 8 символів)
        Block(id="abc", view=10)

def test_negative_view():
    with pytest.raises(ValidationError):
        # Помилка: view менше 0
        Block(id="a1b2c3d4", view=-5)

# Тести для Source
def test_valid_source():
    s = Source(id=1, ip_addr="192.168.0.1", country_code="UA")
    assert s.country_code == "UA"

def test_invalid_ip():
    with pytest.raises(ValidationError):
        # Помилка: неправильний формат IP
        Source(id=1, ip_addr="192.168", country_code="UA")

# Тести для Person
def test_valid_person():
    p = Person(id=10, name="Ivan Soroka", addr="Lviv")
    assert p.name == "Ivan Soroka"

def test_short_name():
    with pytest.raises(ValidationError):
        # Помилка: ім'я має бути мінімум 2 символи
        Person(id=10, name="I", addr="Lviv")