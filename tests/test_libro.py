class Libro:
    def __init__(self, isbn: str, titulo: str, autor: str, disponible: bool = True):
        self._isbn = isbn
        self._titulo = titulo
        self._autor = autor
        self.disponible = disponible

    # Propiedades de solo lectura para isbn, titulo y autor
    @property
    def isbn(self):
        return self._isbn

    @isbn.setter
    def isbn(self, value):
        raise AttributeError("El ISBN no se puede modificar.")

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, value):
        raise AttributeError("El título no se puede modificar.")

    @property
    def autor(self):
        return self._autor

    @autor.setter
    def autor(self, value):
        raise AttributeError("El autor no se puede modificar.")

    # Método para devolver una nueva copia con diferente disponibilidad
    def con_disponibilidad(self, estado: bool):
        return Libro(self._isbn, self._titulo, self._autor, estado)

    # Igualdad e impresión legible
    def __eq__(self, other):
        return (
            isinstance(other, Libro)
            and self.isbn == other.isbn
            and self.titulo == other.titulo
            and self.autor == other.autor
        )

    def __repr__(self):
        return f"Libro({self.isbn!r}, {self.titulo!r}, {self.autor!r}, disponible={self.disponible})"

    def __hash__(self):
        return hash((self.isbn, self.titulo, self.autor))
