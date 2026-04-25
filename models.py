from pydantic import BaseModel, Field

# Клас для блоку
class Block(BaseModel):
    # ID має бути 8 символів (як у твоєму прикладі) або hex-формат
    id: str = Field(pattern=r"^[0-9a-fA-F]{8}$") 
    view: int = Field(ge=0) # Переглядів не може бути менше 0

# Клас для джерела (Source)
class Source(BaseModel):
    id: int = Field(gt=0) # ID має бути більше 0
    ip_addr: str = Field(pattern=r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$")
    country_code: str = Field(min_length=2, max_length=3)

# Клас для особи (Person)
class Person(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(pattern=r"[A-Za-z]+\ [A-Za-z]")
    addr: str