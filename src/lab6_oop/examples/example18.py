from dataclasses import dataclass

@dataclass
class Position:
    name: str
    lon: float = 0.0
    lat: float = 0.0

@dataclass
class Capital(Position):
    country: str #не будет работать

print(Capital('Oslo', 10.8, 59.9, 'Norway'))