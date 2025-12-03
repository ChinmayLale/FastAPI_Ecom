from pydantic import BaseModel
from typing import List, Optional


class Product(BaseModel):
    name: str
    description: Optional[str]
    price: float
    stock: int
    category: Optional[str]
    images: List[str] = []
