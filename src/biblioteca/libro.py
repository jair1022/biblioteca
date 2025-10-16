from dataclasses import dataclass

@dataclass(eq=True, frozen=True)
class Libro:
    isbn: str
    titulo: str
    autor: str
    disponible: bool = True

    def con_disponibilidad(self, disponible: bool) -> "Libro":
        """Devuelve una copia del libro con estado de disponibilidad actualizado."""
        return Libro(isbn=self.isbn, titulo=self.titulo, autor=self.autor, disponible=disponible)
