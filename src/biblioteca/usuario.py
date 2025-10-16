from dataclasses import dataclass, field
from typing import List

@dataclass
class Usuario:
    id: str
    nombre: str
    libros_prestados: List[str] = field(default_factory=list)
