from dataclasses import dataclass


@dataclass
class MenuItem:
    code: str
    name: str
    price: int
